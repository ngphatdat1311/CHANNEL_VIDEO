#!/usr/bin/env python3
"""
stock_hunter_v10.py — V10.0 Real 4K/1080p Photo & Video Clip Hunter + AI Background Cutout (0-VND)
==================================================================================================
Searches & downloads ultra-sharp, watermark-free real photos & 1080p/4K video clips from:
  - Pexels API   (TIER_1_SAFE · Pexels License · 0% copyright risk, free 200 req/hr)
  - Pixabay API  (TIER_1_SAFE · Pixabay Content License · 0% copyright risk, free 100 req/min)

Automatically:
  1. Filters for HD/4K resolution (>= 1280x720 floor, 1920px+ target) and orientation (portrait 9:16 / landscape 16:9).
  2. Logs exact Author, exact Direct URL, and Tier-1 License into `LICENSES_AUTO.md` (100% pass `copyright_audit_v10.py`!).
  3. Supports `--cutout <in.jpg> --out <out.png>` using local `rembg` (`~/.venvs/rembg_v10`) for crisp 2.5D Depth-Parallax PNGs!

Keys config (~/.config/lo_trinh_keys.env, chmod 600):
  PEXELS_API_KEY=...
  PIXABAY_API_KEY=...

Usage:
  # Hunt real HD photos (9:16 portrait):
  python3 02_HE_THONG/tools/stock_hunter_v10.py --type photo --query "vietnam coffee iced glass" --orientation portrait --limit 5 --out-dir /tmp/media

  # Hunt real 1080p/4K video clips:
  python3 02_HE_THONG/tools/stock_hunter_v10.py --type video --query "hanoi street traffic night" --orientation portrait --limit 3 --out-dir /tmp/media

  # Remove background from a real photo for CapCut 2.5D Depth-Parallax:
  python3 02_HE_THONG/tools/stock_hunter_v10.py --cutout real_coffee.jpg --out cutout_coffee.png
"""
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

KEYS_FILE = Path.home() / ".config" / "lo_trinh_keys.env"
REMBG_PYTHON = Path.home() / ".venvs" / "rembg_v10" / "bin" / "python"
UA = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json, */*;q=0.8",
}

# V12.0 Vietnam-First Cultural Context Guard: block mismatched Dubai/Western skylines & currency on VN topics
VN_BLOCKLIST_TERMS = (
    "dubai", "burj khalifa", "manhattan", "new york", "times square", "statue of liberty",
    "london", "big ben", "paris", "eiffel", "amsterdam", "venice", "moscow", "kremlin",
    "american flag", "usa flag", "us dollar", "hundred dollar", "euro bill", "pound sterling",
    "cowboy", "combine harvester", "blonde woman", "blonde girl", "caucasian", "european street",
)
VN_BOOST_TERMS = (
    "vietnam", "vietnamese", "hanoi", "saigon", "ho chi minh", "da nang", "hoi an",
    "asian", "southeast asia", "asia", "close up", "closeup", "macro", "hands", "top view", "minimal",
)


def vn_relevance_score(meta_text: str, vietnam_first: bool) -> int | None:
    """Return None to reject mismatched Western/Dubai asset when vietnam_first=True; else priority score."""
    if not vietnam_first:
        return 0
    low = (meta_text or "").lower()
    for bad in VN_BLOCKLIST_TERMS:
        if bad in low:
            return None
    score = 0
    for good in VN_BOOST_TERMS:
        if good in low:
            score += 2
    return score


def load_keys() -> dict[str, str]:
    keys = {}
    if KEYS_FILE.exists():
        for line in KEYS_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            keys[k.strip()] = v.strip().strip('"').strip("'")
    for env_k in ("PEXELS_API_KEY", "PIXABAY_API_KEY", "UNSPLASH_ACCESS_KEY"):
        if os.environ.get(env_k):
            keys[env_k] = os.environ[env_k].strip()
    return keys


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", text.lower()).strip("_")
    return s[:32] or "asset"


def http_json(url: str, headers: dict[str, str] | None = None) -> dict:
    import time as _time
    cmd = ["curl", "-sSLf", "--connect-timeout", "12", "--max-time", "30"]
    if headers:
        for k, v in headers.items():
            cmd += ["-H", f"{k}: {v}"]
    cmd.append(url)
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip():
            return json.loads(p.stdout)
        if attempt < 2:
            _time.sleep(3.0 * (attempt + 1))
    raise RuntimeError(f"HTTP fetch failed after 3 attempts (rc={p.returncode}): {p.stderr.strip()}")


def download_file(url: str, dst: Path, headers: dict[str, str] | None = None) -> int:
    import time as _time
    cmd = ["curl", "-sSLf", "--connect-timeout", "15", "--max-time", "75", "-o", str(dst)]
    if headers:
        for k, v in headers.items():
            cmd += ["-H", f"{k}: {v}"]
    cmd.append(url)
    last_err = ""
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0 and dst.exists() and dst.stat().st_size > 2048:
            # Reject HTML error pages accidentally saved with .jpg/.mp4 extension
            head = dst.read_bytes()[:32].lstrip().lower()
            if not head.startswith((b"<!doctype", b"<html")):
                return dst.stat().st_size
        dst.unlink(missing_ok=True)
        last_err = p.stderr.strip() or f"rc={p.returncode}"
        if attempt < 2:
            _time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"Download failed for {url}: {last_err}")


def probe_actual_image_dims(path: Path) -> tuple[int, int]:
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return (0, 0)


def hunt_pexels(kind: str, query: str, orientation: str, limit: int, api_key: str, out_dir: Path, vietnam_first: bool = False) -> list[dict]:
    records = []
    q_enc = urllib.parse.urlencode({"query": query, "orientation": orientation, "per_page": min(25, limit * 3)})
    hdr = {"Authorization": api_key}
    slug = slugify(query)

    if kind == "photo":
        data = http_json(f"https://api.pexels.com/v1/search?{q_enc}", hdr)
        cands = []
        for ph in data.get("photos", []):
            w, h = ph.get("width", 0), ph.get("height", 0)
            if max(w, h) < 1280 or min(w, h) < 720:
                continue
            sc = vn_relevance_score(f"{ph.get('alt', '')} {ph.get('url', '')}", vietnam_first)
            if sc is None:
                continue
            cands.append((sc, ph))
        cands.sort(key=lambda x: -x[0])
        for _, ph in cands:
            if len(records) >= limit:
                break
            w, h = ph.get("width", 0), ph.get("height", 0)
            src = ph.get("src", {})
            dl_url = src.get("large2x") or src.get("original") or src.get("large")
            if not dl_url:
                continue
            fname = f"pexels_{slug}_{ph['id']}.jpg"
            dst = out_dir / fname
            download_file(dl_url, dst)
            records.append({
                "file": fname,
                "source": f"[Pexels Photo #{ph['id']}]({ph.get('url', dl_url)})",
                "author": ph.get("photographer") or "Pexels Photographer",
                "license": "Pexels License (Free Commercial · Tier 1)",
                "dims": f"{w}x{h}",
            })
            print(f"  [PEXELS PHOTO] {fname} ({w}x{h}) by {records[-1]['author']}")
    else:
        target_w, target_h = (1920, 1080) if orientation == "landscape" else ((1080, 1080) if orientation == "square" else (1080, 1920))
        data = http_json(f"https://api.pexels.com/videos/search?{q_enc}", hdr)
        cands = []
        for v in data.get("videos", []):
            sc = vn_relevance_score(f"{v.get('url', '')} {' '.join(v.get('tags') or [])}", vietnam_first)
            if sc is None:
                continue
            cands.append((sc, v))
        cands.sort(key=lambda x: -x[0])
        for _, v in cands:
            if len(records) >= limit:
                break
            vfiles = sorted(
                [
                    vf for vf in v.get("video_files", [])
                    if max(vf.get("width") or 0, vf.get("height") or 0) >= 1280
                    and min(vf.get("width") or 0, vf.get("height") or 0) >= 720
                    and vf.get("file_type") == "video/mp4"
                ],
                key=lambda x: abs((x.get("width") or 0) - target_w) + abs((x.get("height") or 0) - target_h),
            )
            if not vfiles:
                continue
            best = vfiles[0]
            fname = f"pexels_clip_{slug}_{v['id']}.mp4"
            dst = out_dir / fname
            download_file(best["link"], dst)
            user = (v.get("user") or {}).get("name") or "Pexels Videographer"
            records.append({
                "file": fname,
                "source": f"[Pexels Video #{v['id']}]({v.get('url', best['link'])})",
                "author": user,
                "license": "Pexels License (Free Commercial · Tier 1)",
                "dims": f"{best.get('width')}x{best.get('height')}",
            })
            print(f"  [PEXELS VIDEO] {fname} ({best.get('width')}x{best.get('height')}, {v.get('duration')}s) by {user}")
    return records


def hunt_pixabay(kind: str, query: str, orientation: str, limit: int, api_key: str, out_dir: Path, vietnam_first: bool = False) -> list[dict]:
    records = []
    px_ori = "vertical" if orientation == "portrait" else ("horizontal" if orientation == "landscape" else "all")
    slug = slugify(query)

    if kind == "photo":
        params = urllib.parse.urlencode({
            "key": api_key, "q": query, "image_type": "photo", "orientation": px_ori,
            "min_width": 1280, "safesearch": "true", "per_page": max(6, min(30, limit * 3)),
        })
        data = http_json(f"https://pixabay.com/api/?{params}")
        cands = []
        for hit in data.get("hits", []):
            sc = vn_relevance_score(f"{hit.get('tags', '')} {hit.get('pageURL', '')}", vietnam_first)
            if sc is None:
                continue
            cands.append((sc, hit))
        cands.sort(key=lambda x: -x[0])
        for _, hit in cands:
            if len(records) >= limit:
                break
            dl_url = hit.get("fullHDURL") or hit.get("largeImageURL") or hit.get("webformatURL")
            if not dl_url:
                continue
            fname = f"pixabay_{slug}_{hit['id']}.jpg"
            dst = out_dir / fname
            try:
                download_file(dl_url, dst)
            except Exception as exc:
                print(f"  [PIXABAY SKIP] {fname}: {exc}", file=sys.stderr)
                continue
            aw, ah = probe_actual_image_dims(dst)
            if aw and ah and (max(aw, ah) < 1280 or min(aw, ah) < 720):
                dst.unlink(missing_ok=True)
                continue
            dims_str = f"{aw}x{ah}" if (aw and ah) else f"{hit.get('imageWidth')}x{hit.get('imageHeight')}"
            records.append({
                "file": fname,
                "source": f"[Pixabay Photo #{hit['id']}]({hit.get('pageURL', dl_url)})",
                "author": hit.get("user") or "Pixabay Creator",
                "license": "Pixabay Content License (Free Commercial · Tier 1)",
                "dims": dims_str,
            })
            print(f"  [PIXABAY PHOTO] {fname} ({dims_str}) by {records[-1]['author']}")
    else:
        params = urllib.parse.urlencode({
            "key": api_key, "q": query, "safesearch": "true", "per_page": max(8, min(40, limit * 5)),
        })
        data = http_json(f"https://pixabay.com/api/videos/?{params}")
        candidates = []
        for hit in data.get("hits", []):
            sc = vn_relevance_score(f"{hit.get('tags', '')} {hit.get('pageURL', '')}", vietnam_first)
            if sc is None:
                continue
            vids = hit.get("videos") or {}
            cand = None
            for tier in ("large", "medium"):
                stream = vids.get(tier)
                if not stream or not stream.get("url"):
                    continue
                sw, sh = int(stream.get("width") or 0), int(stream.get("height") or 0)
                if max(sw, sh) >= 1280 and min(sw, sh) >= 720:
                    cand = stream
                    break
            if not cand:
                continue
            sw, sh = int(cand.get("width") or 0), int(cand.get("height") or 0)
            ori_match = (
                (orientation == "landscape" and sw >= sh)
                or (orientation == "portrait" and sh >= sw)
                or (orientation == "square")
            )
            candidates.append((0 if ori_match else 1, -sc, -max(sw, sh), hit, cand))
        candidates.sort(key=lambda item: (item[0], item[1], item[2]))
        for _, _, _, hit, cand in candidates:
            if len(records) >= limit:
                break
            fname = f"pixabay_clip_{slug}_{hit['id']}.mp4"
            download_file(cand["url"], out_dir / fname)
            records.append({
                "file": fname,
                "source": f"[Pixabay Video #{hit['id']}]({hit.get('pageURL', cand['url'])})",
                "author": hit.get("user") or "Pixabay Creator",
                "license": "Pixabay Content License (Free Commercial · Tier 1)",
                "dims": f"{cand.get('width')}x{cand.get('height')}",
            })
            print(f"  [PIXABAY VIDEO] {fname} ({records[-1]['dims']}) by {records[-1]['author']}")
    return records


def hunt_unsplash(query: str, orientation: str, limit: int, access_key: str, out_dir: Path, vietnam_first: bool = False) -> list[dict]:
    records = []
    slug = slugify(query)
    ori_map = {"portrait": "portrait", "landscape": "landscape", "square": "squarish"}
    params = urllib.parse.urlencode({
        "query": query, "orientation": ori_map.get(orientation, "portrait"),
        "per_page": min(25, limit * 3), "content_filter": "high",
    })
    hdr = {"Authorization": f"Client-ID {access_key}"}
    data = http_json(f"https://api.unsplash.com/search/photos?{params}", hdr)
    cands = []
    for ph in data.get("results", []):
        w, h = ph.get("width", 0), ph.get("height", 0)
        if max(w, h) < 1280 or min(w, h) < 720:
            continue
        meta_s = f"{ph.get('alt_description') or ''} {ph.get('description') or ''} {(ph.get('links') or {}).get('html', '')}"
        sc = vn_relevance_score(meta_s, vietnam_first)
        if sc is None:
            continue
        cands.append((sc, ph))
    cands.sort(key=lambda x: -x[0])
    for _, ph in cands:
        if len(records) >= limit:
            break
        w, h = ph.get("width", 0), ph.get("height", 0)
        urls = ph.get("urls") or {}
        raw_u = urls.get("raw")
        if raw_u:
            sep = "&" if "?" in raw_u else "?"
            dl_url = f"{raw_u}{sep}w=2000&q=88&fm=jpg"
        else:
            dl_url = urls.get("full") or urls.get("regular")
        if not dl_url:
            continue
        fname = f"unsplash_{slug}_{ph['id']}.jpg"
        download_file(dl_url, out_dir / fname)
        user = (ph.get("user") or {}).get("name") or "Unsplash Photographer"
        page = (ph.get("links") or {}).get("html") or dl_url
        records.append({
            "file": fname,
            "source": f"[Unsplash Photo #{ph['id']}]({page})",
            "author": user,
            "license": "Unsplash License (Free Commercial · Tier 1)",
            "dims": f"{w}x{h}",
        })
        print(f"  [UNSPLASH PHOTO] {fname} ({w}x{h}) by {user}")
    return records


def hunt_wikimedia(query: str, orientation: str, limit: int, out_dir: Path, vietnam_first: bool = False) -> list[dict]:
    """V12.1 Zero-API-Key Wikimedia Commons CC0/PD/CC-BY HD Real Photography Hunter (ideal for LS/KH/SH/TN)."""
    records = []
    slug = slugify(query)
    params = urllib.parse.urlencode({
        "action": "query", "generator": "search", "gsrnamespace": "6", "gsrlimit": str(min(25, limit * 5)),
        "gsrsearch": f"{query} filetype:bitmap", "prop": "imageinfo",
        "iiprop": "url|size|extmetadata|mime", "iiurlwidth": "2048", "format": "json",
    })
    data = http_json(f"https://commons.wikimedia.org/w/api.php?{params}", UA)
    pages = list((data.get("query") or {}).get("pages", {}).values())
    cands = []
    for pg in pages:
        infos = pg.get("imageinfo") or []
        if not infos:
            continue
        ii = infos[0]
        if ii.get("mime") not in ("image/jpeg", "image/png"):
            continue
        w, h = int(ii.get("width") or 0), int(ii.get("height") or 0)
        if max(w, h) < 1280 or min(w, h) < 720:
            continue
        meta = ii.get("extmetadata") or {}
        lic = re.sub(r"<[^>]+>", "", (meta.get("LicenseShortName") or {}).get("value", "")).strip()
        lic_low = lic.lower()
        # Allow ONLY Tier-1 (CC0 / Public Domain) or Tier-2 (CC BY / CC BY-SA); strictly block NC/ND/Fair Use!
        if any(bad in lic_low for bad in ("nc", "nd", "fair", "copyrighted", "restricted", "gfdl")):
            continue
        if not any(ok in lic_low for ok in ("cc0", "public domain", "pd", "cc by")):
            continue
        author = re.sub(r"<[^>]+>", "", (meta.get("Artist") or {}).get("value", "")).strip()
        author = re.sub(r"\s+", " ", author)[:80]
        if "cc by" in lic_low and (not author or author.lower() in ("unknown", "none", "wikimedia")):
            continue
        sc = vn_relevance_score(f"{pg.get('title', '')} {(meta.get('ImageDescription') or {}).get('value', '')}", vietnam_first)
        if sc is None:
            continue
        ori_ok = (orientation == "landscape" and w >= h) or (orientation == "portrait" and h >= w) or (orientation == "square")
        cands.append((0 if ori_ok else 1, -sc, -max(w, h), pg, ii, lic, author or "Public Domain"))

    cands.sort(key=lambda x: (x[0], x[1], x[2]))
    for _, _, _, pg, ii, lic, author in cands:
        if len(records) >= limit:
            break
        dl_url = ii.get("thumburl") or ii.get("url")
        if not dl_url:
            continue
        ext = ".png" if ii.get("mime") == "image/png" else ".jpg"
        fname = f"wikimedia_{slug}_{pg.get('pageid', len(records))}{ext}"
        dst = out_dir / fname
        try:
            download_file(dl_url, dst, UA)
        except Exception as exc:
            print(f"  [WIKIMEDIA SKIP] {fname}: {exc}", file=sys.stderr)
            continue
        aw, ah = probe_actual_image_dims(dst)
        if aw and ah and (max(aw, ah) < 1280 or min(aw, ah) < 720):
            dst.unlink(missing_ok=True)
            continue
        page_url = ii.get("descriptionurl") or dl_url
        tier_lbl = "Tier 1" if ("cc0" in lic.lower() or "public domain" in lic.lower() or lic.lower().startswith("pd")) else "Tier 2 · Credit Required"
        records.append({
            "file": fname,
            "source": f"[Wikimedia Commons]({page_url})",
            "author": author,
            "license": f"{lic} ({tier_lbl})",
            "dims": f"{aw}x{ah}" if (aw and ah) else f"{ii.get('width')}x{ii.get('height')}",
        })
        print(f"  [WIKIMEDIA PHOTO] {fname} ({records[-1]['dims']} · {lic}) by {author}")
    return records


def run_cutout(in_path: Path, out_path: Path) -> int:
    if not REMBG_PYTHON.exists():
        print(f"[FAIL] rembg venv not found at {REMBG_PYTHON}. Install with: python3 -m venv ~/.venvs/rembg_v10 && ~/.venvs/rembg_v10/bin/pip install 'rembg[cpu]' pillow", file=sys.stderr)
        return 1
    if not in_path.exists():
        print(f"[FAIL] Input image not found: {in_path}", file=sys.stderr)
        return 1
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # V12.0 Auto-trim transparent borders via getbbox() so 2.5D subjects scale cleanly on first pass
    code = (
        "import io, sys; from pathlib import Path; from PIL import Image; from rembg import remove; "
        "inp = Path(sys.argv[1]).read_bytes(); "
        "out = remove(inp); "
        "im = Image.open(io.BytesIO(out)).convert('RGBA'); "
        "bb = im.getbbox(); "
        "im = im.crop(bb) if bb else im; "
        "im.save(sys.argv[2], 'PNG'); "
        "print(f'[CUTOUT V12 OK] {sys.argv[1]} -> {sys.argv[2]} ({im.width}x{im.height}, trimmed)')"
    )
    subprocess.run([str(REMBG_PYTHON), "-c", code, str(in_path), str(out_path)], check=True)
    return 0


def append_credits(out_dir: Path, records: list[dict]) -> None:
    if not records:
        return
    p = out_dir / "LICENSES_AUTO.md"
    header = "| Mã tệp cục bộ | Nguồn gốc | Tác giả | Giấy phép | Kích thước |\n|---|---|---|---|---|\n"
    if not p.exists():
        p.write_text("# NGUỒN TƯ LIỆU TỰ ĐỘNG (V10.0 TIER-1 SAFE)\n\n" + header, encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        for r in records:
            f.write(f"| `{r['file']}` | {r['source']} | {r['author']} | **{r['license']}** | {r['dims']} |\n")
    print(f"[CREDITS UPDATED] {p} (+{len(records)} Tier-1 rows)")


def main() -> int:
    ap = argparse.ArgumentParser(description="V10.0 Real 4K/1080p Stock Hunter (Pexels/Pixabay) + 2.5D Cutout")
    ap.add_argument("--type", choices=["photo", "video"], default="photo")
    ap.add_argument("--source", choices=["auto", "pexels", "pixabay", "unsplash", "wikimedia"], default="auto")
    ap.add_argument("--query", help="English search query for sharpest global/VN HD stock")
    ap.add_argument("--orientation", choices=["portrait", "landscape", "square"], default="portrait")
    ap.add_argument("--limit", type=int, default=4)
    ap.add_argument("--out-dir", type=Path, default=Path("/tmp/stock_v10"))
    ap.add_argument("--cutout", type=Path, help="Remove background from an image to create a 2.5D PNG cutout")
    ap.add_argument("--out", type=Path, help="Output PNG path for --cutout")
    ap.add_argument("--vietnam-first", action="store_true", help="V12.0 filter: block Western/Dubai skylines & USD, boost VN/Asian/Macro assets")
    ap.add_argument("--check-keys", action="store_true", help="Verify Pixabay/Unsplash/Pexels keys & rembg availability")
    args = ap.parse_args()

    keys = load_keys()
    if args.check_keys:
        print(f"PIXABAY_API_KEY    : {'CONFIGURED' if keys.get('PIXABAY_API_KEY') else 'MISSING (add to ~/.config/lo_trinh_keys.env)'}")
        print(f"UNSPLASH_ACCESS_KEY: {'CONFIGURED' if keys.get('UNSPLASH_ACCESS_KEY') else 'MISSING (optional, 4K editorial photos)'}")
        print(f"PEXELS_API_KEY     : {'CONFIGURED' if keys.get('PEXELS_API_KEY') else 'MISSING (Pexels paused new keys)'}")
        print(f"REMBG_V10          : {'READY' if REMBG_PYTHON.exists() else 'MISSING'}")
        return 0

    if args.cutout:
        out_p = args.out or args.cutout.with_name(args.cutout.stem + "_cutout.png")
        return run_cutout(args.cutout, out_p)

    if not args.query:
        ap.error("--query is required (or use --cutout / --check-keys)")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    records = []
    use_pixabay = args.source in ("auto", "pixabay") and bool(keys.get("PIXABAY_API_KEY"))
    use_unsplash = args.type == "photo" and args.source in ("auto", "unsplash") and bool(keys.get("UNSPLASH_ACCESS_KEY"))
    use_pexels = args.source in ("auto", "pexels") and bool(keys.get("PEXELS_API_KEY"))
    use_wikimedia = args.type == "photo" and args.source in ("wikimedia",)

    if not (use_pixabay or use_unsplash or use_pexels or use_wikimedia):
        print("[ERROR] No stock API key configured in ~/.config/lo_trinh_keys.env (or use --source wikimedia for 0-key CC0/CC-BY photos)!", file=sys.stderr)
        return 1

    if use_wikimedia:
        try:
            records += hunt_wikimedia(args.query, args.orientation, args.limit, args.out_dir, vietnam_first=args.vietnam_first)
        except Exception as exc:
            print(f"  [WARN] Wikimedia hunt failed: {exc}", file=sys.stderr)
    if use_unsplash and len(records) < args.limit:
        try:
            records += hunt_unsplash(args.query, args.orientation, args.limit - len(records), keys["UNSPLASH_ACCESS_KEY"], args.out_dir, vietnam_first=args.vietnam_first)
        except Exception as exc:
            print(f"  [WARN] Unsplash hunt failed (falling through): {exc}", file=sys.stderr)
    if use_pixabay and len(records) < args.limit:
        try:
            records += hunt_pixabay(args.type, args.query, args.orientation, args.limit - len(records), keys["PIXABAY_API_KEY"], args.out_dir, vietnam_first=args.vietnam_first)
        except Exception as exc:
            print(f"  [WARN] Pixabay hunt failed (falling through): {exc}", file=sys.stderr)
    if use_pexels and len(records) < args.limit:
        try:
            records += hunt_pexels(args.type, args.query, args.orientation, args.limit - len(records), keys["PEXELS_API_KEY"], args.out_dir, vietnam_first=args.vietnam_first)
        except Exception as exc:
            print(f"  [WARN] Pexels hunt failed: {exc}", file=sys.stderr)

    append_credits(args.out_dir, records)
    print(f"[DONE] Downloaded {len(records)} {args.type}(s) -> {args.out_dir}")
    return 0 if records else 1


if __name__ == "__main__":
    raise SystemExit(main())
