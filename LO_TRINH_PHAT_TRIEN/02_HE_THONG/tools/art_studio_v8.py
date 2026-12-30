#!/usr/bin/env python3
"""
V8.5 Zero-Cost (0 VND) 2D Art Studio — Cloudflare Workers AI Auto-Fallback Engine
=================================================================================
Eliminates evening `503 MODEL_CAPACITY_EXHAUSTED` bottlenecks by adding a 0 VND,
no-credit-card Cloudflare Workers AI backend (10,000 free Neurons/day) alongside
Antigravity's built-in `image-generator`.

Models supported (all on Cloudflare Workers AI Free Tier):
  1. @cf/black-forest-labs/flux-2-klein-9b   — Best for 2D characters & multi-reference pose consistency
  2. @cf/leonardo/phoenix-1.0                — Rich hand-painted 2D editorial & storybook backgrounds/characters
  3. @cf/black-forest-labs/flux-1-schnell    — Ultra-fast, lowest Neuron usage (max daily video volume!)

Credentials are loaded from env vars or ~/.config/lo_trinh_keys.env (chmod 600, never stored in SAN_PHAM!):
  CLOUDFLARE_ACCOUNT_ID=...
  CLOUDFLARE_API_TOKEN=...
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

KEY_FILE = Path.home() / ".config" / "lo_trinh_keys.env"
REMBG_PYTHON = Path.home() / ".venvs" / "rembg_v10" / "bin" / "python"
V9_IDENTITIES = Path(__file__).resolve().parents[1] / "config" / "v9_channel_identities.json"

MODELS = {
    "flux2_klein_9b": "@cf/black-forest-labs/flux-2-klein-9b",
    "flux2_klein_4b": "@cf/black-forest-labs/flux-2-klein-4b",
    "phoenix": "@cf/leonardo/phoenix-1.0",
    "lucid": "@cf/leonardo/lucid-origin",
    "flux_schnell": "@cf/black-forest-labs/flux-1-schnell",
}

PRESET_CHAINS = {
    "editorial_plate": ["phoenix", "lucid", "flux2_klein_9b", "flux_schnell"],
    "character": ["flux2_klein_9b", "phoenix", "flux_schnell"],
    "background": ["phoenix", "flux_schnell", "flux2_klein_4b"],
    "fast": ["flux_schnell", "flux2_klein_4b", "phoenix"],
}


def apply_channel_style_lock(channel_code: str | None, prompt: str, negative: str) -> tuple[str, str]:
    """V9.0 Anti-Copy-Paste Lock: inject each channel's bespoke visual universe & negative guard."""
    if not channel_code or not V9_IDENTITIES.exists():
        return prompt, negative
    cfg = json.loads(V9_IDENTITIES.read_text(encoding="utf-8"))
    ch = cfg.get("channels", {}).get(channel_code.upper())
    if not ch:
        return prompt, negative
    p_lock = ch.get("art_prompt_lock", "").strip()
    n_lock = ch.get("art_negative_lock", "").strip()
    final_p = f"{prompt.strip()}, {p_lock}" if p_lock else prompt
    final_n = f"{negative.strip()}, {n_lock}" if n_lock else negative
    return final_p, final_n


def load_all_credentials():
    """Load 1 or more Cloudflare (account_id, api_token) pairs from env or ~/.config/lo_trinh_keys.env.
    Supports CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_API_TOKEN and numbered pairs _2, _3, _4, ...
    for automatic multi-account failover (10,000 free Neurons/day per account!)."""
    kv = dict(os.environ)
    if KEY_FILE.exists():
        for raw in KEY_FILE.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k not in kv or not kv[k]:
                kv[k] = v

    pairs = []
    # Primary (unnumbered or _1)
    for suffix in ["", "_1", "_2", "_3", "_4", "_5", "_6", "_7", "_8", "_9", "_10"]:
        acct = kv.get(f"CLOUDFLARE_ACCOUNT_ID{suffix}", "").strip()
        tok = kv.get(f"CLOUDFLARE_API_TOKEN{suffix}", "").strip()
        if acct and tok and (acct, tok) not in pairs:
            pairs.append((acct, tok))
    return pairs


def _build_multipart(fields, files=None):
    boundary = "----AntigravityV85ArtStudioBoundary98765"
    parts = []
    for name, val in fields.items():
        if val is None:
            continue
        parts.append(f"--{boundary}\r\n".encode())
        parts.append(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode())
        parts.append(str(val).encode("utf-8"))
        parts.append(b"\r\n")
    for name, filepath in (files or []):
        p = Path(filepath)
        mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
        parts.append(f"--{boundary}\r\n".encode())
        parts.append(
            f'Content-Disposition: form-data; name="{name}"; filename="{p.name}"\r\n'.encode()
        )
        parts.append(f"Content-Type: {mime}\r\n\r\n".encode())
        parts.append(p.read_bytes())
        parts.append(b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    body = b"".join(parts)
    return body, f"multipart/form-data; boundary={boundary}"


def _decode_cf_image_response(raw_bytes, content_type):
    if "application/json" in (content_type or "").lower() or raw_bytes[:1] == b"{":
        data = json.loads(raw_bytes.decode("utf-8"))
        if not data.get("success", True):
            raise RuntimeError(f"Cloudflare API error: {data.get('errors')}")
        res = data.get("result", data)
        if isinstance(res, dict) and "image" in res:
            return base64.b64decode(res["image"])
        raise RuntimeError(f"Unexpected JSON response keys: {list(data.keys())}")
    return raw_bytes


def call_cloudflare_model(acct, tok, model_key, prompt, width, height, steps=None, negative_prompt=None, seed=None, ref_images=None):
    # Snap dimensions to multiples of 16 (required by Flux & Phoenix Workers AI endpoints)
    width = max(256, (int(width) // 16) * 16)
    height = max(256, (int(height) // 16) * 16)
    model_id = MODELS[model_key]
    url = f"https://api.cloudflare.com/client/v4/accounts/{acct}/ai/run/{model_id}"
    headers = {"Authorization": f"Bearer {tok}"}

    if model_key in ("flux2_klein_9b", "flux2_klein_4b"):
        fields = {"prompt": prompt, "width": width, "height": height}
        if steps:
            fields["steps"] = steps
        if seed is not None:
            fields["seed"] = seed
        files = []
        if ref_images and model_key == "flux2_klein_9b":
            for idx, rp in enumerate(ref_images[:4]):
                field_name = f"input_image_{idx}"
                files.append((field_name, rp))
        body, ctype = _build_multipart(fields, files=files)
        headers["Content-Type"] = ctype
    elif model_key in ("phoenix", "lucid"):
        payload = {
            "prompt": prompt,
            "width": width,
            "height": height,
            "num_steps": steps or 22,
            "guidance": 4.0,
        }
        if negative_prompt:
            payload["negative_prompt"] = negative_prompt
        if seed is not None:
            payload["seed"] = seed
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    else:
        # flux_schnell
        payload = {
            "prompt": prompt,
            "steps": min(8, steps or 6),
        }
        if seed is not None:
            payload["seed"] = seed
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                raw = resp.read()
                ctype = resp.headers.get("Content-Type", "")
            return _decode_cf_image_response(raw, ctype)
        except urllib.error.HTTPError as exc:
            if exc.code in (502, 503, 504) and attempt == 0:
                time.sleep(2.0)
                continue
            raise


def save_image(raw_bytes, out_path, target_size=None, remove_bg=False):
    from PIL import Image
    import io

    out_p = Path(out_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    img = Image.open(io.BytesIO(raw_bytes))
    if target_size:
        img = img.resize(target_size, Image.Resampling.LANCZOS)
    if remove_bg:
        img = remove_solid_bg(img)
        if out_p.suffix.lower() != ".png":
            out_p = out_p.with_suffix(".png")
        img.save(out_p, "PNG", optimize=True)
    else:
        if out_p.suffix.lower() in (".jpg", ".jpeg"):
            img.convert("RGB").save(out_p, "JPEG", quality=94)
        else:
            img.save(out_p, "PNG", optimize=True)
    return out_p


def remove_solid_bg(img, tol=36):
    """Zero-dependency pure-Pillow border flood-fill background removal + auto tight-crop (immune to missing numpy!)."""
    from collections import deque
    import math

    rgba = img.convert("RGBA")
    w, h = rgba.size
    px = rgba.load()
    corners = [px[0, 0][:3], px[w - 1, 0][:3], px[0, h - 1][:3], px[w - 1, h - 1][:3]]
    bg_r = sorted(c[0] for c in corners)[1]
    bg_g = sorted(c[1] for c in corners)[1]
    bg_b = sorted(c[2] for c in corners)[1]
    tol_sq = float(tol * tol)

    def near_bg(x, y):
        r, g, b, _ = px[x, y]
        dr = r - bg_r
        dg = g - bg_g
        db = b - bg_b
        return (dr * dr + dg * dg + db * db) <= tol_sq

    visited = bytearray(w * h)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            idx = y * w + x
            if not visited[idx] and near_bg(x, y):
                visited[idx] = 1
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            idx = y * w + x
            if not visited[idx] and near_bg(x, y):
                visited[idx] = 1
                q.append((x, y))

    while q:
        cx, cy = q.popleft()
        r, g, b, _ = px[cx, cy]
        px[cx, cy] = (r, g, b, 0)
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                idx = ny * w + nx
                if not visited[idx] and near_bg(nx, ny):
                    visited[idx] = 1
                    q.append((nx, ny))

    bb = rgba.getbbox()
    return rgba.crop(bb) if bb else rgba


def main():
    ap = argparse.ArgumentParser(description="V9.0 0-VND 10-Studio Bespoke Art Engine (Cloudflare Workers AI)")
    ap.add_argument("--check", action="store_true", help="Check Cloudflare credentials")
    ap.add_argument("--channel", type=str, default=None, help="V9.0 Channel code (KH/LS/SH/LK/TC/TT/SA/TN/QL/MB) for automatic bespoke style lock")
    ap.add_argument("--preset", choices=list(PRESET_CHAINS.keys()), default="editorial_plate")
    ap.add_argument("--model", choices=list(MODELS.keys()), default=None, help="Force specific model")
    ap.add_argument("--prompt", type=str, default="")
    ap.add_argument("--negative", type=str, default="text, watermark, logo, deformed hands, blurry, anime, cartoon podium")
    ap.add_argument("--width", type=int, default=1024)
    ap.add_argument("--height", type=int, default=1024)
    ap.add_argument("--steps", type=int, default=None)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--ref", action="append", default=[], help="Reference image path(s) for flux2_klein_9b")
    ap.add_argument("--remove-bg", action="store_true", help="Remove solid background to transparent PNG")
    ap.add_argument("--account", type=int, default=0, help="Prefer specific account index (1-based), falls back to others")
    ap.add_argument("--out", type=str, default="")
    args = ap.parse_args()

    pairs = load_all_credentials()
    if args.check:
        if not pairs:
            print(f"[MISSING KEYS] Put CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN in {KEY_FILE}")
            sys.exit(1)
        for idx, (acct, _) in enumerate(pairs, 1):
            print(f"[OK] Cloudflare Account #{idx}: {acct[:6]}...{acct[-4:]}")
        print(f"[TOTAL FREE POOL] {len(pairs)} account(s) = ~{len(pairs) * 10000:,} Neurons/day (0 VND!)")
        sys.exit(0)

    if not pairs:
        print(f"[ERROR] Missing Cloudflare credentials. Save them in {KEY_FILE} (0 VND, no credit card!).", file=sys.stderr)
        sys.exit(2)
    if not args.prompt or not args.out:
        print("[ERROR] --prompt and --out are required.", file=sys.stderr)
        sys.exit(2)

    # Order accounts: if --account N requested, try N first then rotate through rest;
    # otherwise auto-balance via hash of output filename so multiple accounts share Neurons evenly!
    indexed_pairs = list(enumerate(pairs, 1))
    if 1 <= args.account <= len(pairs):
        start_i = args.account - 1
    else:
        start_i = sum(ord(c) for c in Path(args.out).name) % len(pairs)
    ordered_pairs = indexed_pairs[start_i:] + indexed_pairs[:start_i]

    final_prompt, final_negative = apply_channel_style_lock(args.channel, args.prompt, args.negative)
    chain = [args.model] if args.model else PRESET_CHAINS[args.preset]
    last_err = None
    for mkey in chain:
        for acct_idx, (acct, tok) in ordered_pairs:
            try:
                ch_tag = f" [{args.channel.upper()} LOCK]" if args.channel else ""
                print(f"[ART STUDIO V9.0]{ch_tag} Account #{acct_idx} -> Cloudflare {MODELS[mkey]} ({args.width}x{args.height})...")
                raw = call_cloudflare_model(
                    acct, tok, mkey, final_prompt, args.width, args.height,
                    steps=args.steps, negative_prompt=final_negative, seed=args.seed, ref_images=args.ref
                )
                saved = save_image(raw, args.out, remove_bg=args.remove_bg)
                print(f"[SUCCESS] Account #{acct_idx} {MODELS[mkey]} -> {saved} ({saved.stat().st_size:,} B)")
                sys.exit(0)
            except urllib.error.HTTPError as e:
                detail = e.read().decode("utf-8", errors="ignore")[:300]
                print(f"  [WARN] Account #{acct_idx} {mkey} HTTP {e.code}: {detail}", file=sys.stderr)
                last_err = f"Acct#{acct_idx} HTTP {e.code}: {detail}"
            except Exception as e:
                print(f"  [WARN] Account #{acct_idx} {mkey} failed: {e}", file=sys.stderr)
                last_err = str(e)

    print(f"[FAIL] All accounts/models failed. Last error: {last_err}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
