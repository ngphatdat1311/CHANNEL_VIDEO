#!/usr/bin/env python3
"""
media_curator_v10.py — V10.0 Real HD Media Quality & Sharpness Gate (0-VND · PIL + ffprobe)
===========================================================================================
Directly enforces the Owner V10.0 Mandate (2026-12-14):
  "Các video hiện nay đều sử dụng hình ảnh thực tế, phải biết chọn lọc hình ảnh,
   lấy những hình ảnh nét độ phân giải cao, chứ không phải muốn lấy gì thì lấy."

Checks every image & real video clip in an episode's media folder BEFORE Stage 4/5:
  1. Resolution Floor (HARD FAIL):
     - Photos: long edge >= 1280px AND short edge >= 720px (target >= 1920px Full HD/4K).
     - Videos: >= 1280x720 (720p min, 1080p target) AND >= 23.9 fps.
  2. Sharpness / Motion-Blur Score (HARD FAIL < 10.0 · WARN < 18.0):
     - Measures normalized edge-gradient energy (PIL FIND_EDGES std/mean) on a 720px-normalized
       center crop to catch blurry Wikimedia snapshots, upscaled thumbs, and motion-blurred photos!
  3. Exposure & Contrast Sanity:
     - Flags blown-out washed-out images (mean luma > 238) or crushed pitch-black images (< 18).
  4. Asset Repetition Audit (optional --storyboard / --beats JSON):
     - Enforces <= 2 uses per photo in a Short (zero repetitive slideshow feel!).

Usage:
  python3 02_HE_THONG/tools/media_curator_v10.py --dir <media_folder> [--out media_audit_v10.json] [--format short|long]
"""
import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image, ImageFilter, ImageStat

IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
VID_EXTS = {".mp4", ".mov", ".webm", ".mkv", ".ogv"}


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def compute_sharpness_score(img: Image.Image) -> tuple[float, float, float]:
    """Return (sharpness_score, mean_luma, contrast_std) on a standardized 720px crop."""
    gray = img.convert("L")
    w, h = gray.size
    # Standardize long edge to 720px so resolution doesn't artificially skew blur score
    scale = 720.0 / max(w, h)
    nw, nh = max(64, int(w * scale)), max(64, int(h * scale))
    resized = gray.resize((nw, nh), Image.Resampling.LANCZOS)

    # Focus on central 80% region where the real subject lives
    mx, my = int(nw * 0.10), int(nh * 0.10)
    center = resized.crop((mx, my, nw - mx, nh - my))

    stat_base = ImageStat.Stat(center)
    mean_luma = float(stat_base.mean[0])
    contrast_std = float(stat_base.stddev[0])

    edges = center.filter(ImageFilter.FIND_EDGES)
    # Trim 2px border artifact from FIND_EDGES
    ew, eh = edges.size
    edges_inner = edges.crop((2, 2, max(4, ew - 2), max(4, eh - 2)))
    edge_stat = ImageStat.Stat(edges_inner)
    # Combined edge mean + stddev gives a reliable sharpness proxy (typical crisp photo: 22-65, blurry: < 12)
    sharpness = float(edge_stat.mean[0] * 0.45 + edge_stat.stddev[0] * 0.55)
    return round(sharpness, 2), round(mean_luma, 1), round(contrast_std, 1)


def audit_image(path: Path) -> dict:
    fails: list[str] = []
    warns: list[str] = []
    try:
        with Image.open(path) as im:
            w, h = im.size
            fmt = im.format or path.suffix.upper().lstrip(".")
            sharp, luma, contrast = compute_sharpness_score(im)
    except Exception as exc:
        return {
            "file": path.name,
            "type": "image",
            "status": "FAIL",
            "fails": [f"Cannot decode image: {exc}"],
            "warns": [],
        }

    long_edge = max(w, h)
    short_edge = min(w, h)
    aspect = round(w / max(1, h), 2)
    size_kb = round(path.stat().st_size / 1024.0, 1)

    if long_edge < 1280 or short_edge < 720:
        fails.append(f"LOW_RES ({w}x{h} < 1280x720 minimum HD floor)")
    elif long_edge < 1920:
        warns.append(f"SUB_FHD ({w}x{h}; prefer >= 1920px long edge for crisp CapCut punch-zooms)")

    if sharp < 10.5:
        fails.append(f"BLURRY_OR_SOFT (sharpness={sharp} < 10.5 — reject motion blur / out-of-focus!)")
    elif sharp < 16.0:
        warns.append(f"SOFT_FOCUS (sharpness={sharp} < 16.0 — inspect closely via read_file before using)")

    if luma > 238:
        warns.append(f"OVEREXPOSED (mean_luma={luma} > 238)")
    elif luma < 18:
        warns.append(f"UNDEREXPOSED (mean_luma={luma} < 18)")

    if contrast < 20:
        warns.append(f"FLAT_CONTRAST (std={contrast} < 20)")

    if size_kb < 60 and long_edge >= 1280:
        warns.append(f"HEAVY_COMPRESSION ({size_kb} KB for {w}x{h} — check for JPEG artifacts)")

    status = "FAIL" if fails else ("WARN" if warns else "PASS")
    return {
        "file": path.name,
        "type": "image",
        "width": w,
        "height": h,
        "aspect": aspect,
        "format": fmt,
        "size_kb": size_kb,
        "sharpness": sharp,
        "mean_luma": luma,
        "contrast_std": contrast,
        "status": status,
        "fails": fails,
        "warns": warns,
    }


def audit_video(path: Path) -> dict:
    fails: list[str] = []
    warns: list[str] = []
    try:
        out = subprocess.check_output(
            [
                "ffprobe", "-v", "error",
                "-select_streams", "v:0",
                "-show_entries", "stream=width,height,r_frame_rate,codec_name,duration",
                "-show_entries", "format=duration,size",
                "-of", "json", str(path),
            ],
            text=True,
        )
        data = json.loads(out)
        st = data["streams"][0]
        w = int(st.get("width", 0))
        h = int(st.get("height", 0))
        fps_str = st.get("r_frame_rate", "0/1")
        num, den = fps_str.split("/") if "/" in fps_str else (fps_str, "1")
        fps = round(float(num) / max(1.0, float(den)), 2)
        dur = round(float(st.get("duration") or data.get("format", {}).get("duration") or 0.0), 2)
        codec = st.get("codec_name", "unknown")
    except Exception as exc:
        return {
            "file": path.name,
            "type": "video",
            "status": "FAIL",
            "fails": [f"ffprobe failed: {exc}"],
            "warns": [],
        }

    long_edge = max(w, h)
    short_edge = min(w, h)
    if long_edge < 1280 or short_edge < 720:
        fails.append(f"LOW_RES_VIDEO ({w}x{h} < 1280x720 HD floor)")
    elif long_edge < 1920:
        warns.append(f"HD_720P_VIDEO ({w}x{h}; prefer 1080p+ for 9:16/16:9 crop)")

    if fps < 23.5:
        fails.append(f"LOW_FPS ({fps} fps < 23.5 fps — choppy motion)")

    if dur < 1.2:
        warns.append(f"VERY_SHORT_CLIP ({dur}s < 1.2s)")

    status = "FAIL" if fails else ("WARN" if warns else "PASS")
    return {
        "file": path.name,
        "type": "video",
        "width": w,
        "height": h,
        "fps": fps,
        "duration_s": dur,
        "codec": codec,
        "status": status,
        "fails": fails,
        "warns": warns,
    }


def audit_repetition(storyboard_path: Path, known_files: set[str], max_uses: int = 2) -> tuple[list[str], list[str], dict]:
    """V10.4 Anti-Repetition Audit:
    - Enforces <= max_uses (default 2) appearances per photo/clip across the ENTIRE episode.
    - Enforces 0 overlapping timestamp windows when a video clip is used twice in JSON beats/scenes.
    """
    fails: list[str] = []
    warns: list[str] = []
    usage_counts: Counter[str] = Counter()
    clip_windows: dict[str, list[tuple[float, float, str]]] = defaultdict(list)

    if not storyboard_path.exists():
        return [f"STORYBOARD_NOT_FOUND: {storyboard_path}"], [], {}

    raw = storyboard_path.read_text(encoding="utf-8", errors="ignore")
    if storyboard_path.suffix.lower() == ".json":
        try:
            data = json.loads(raw)
        except Exception as exc:
            return [f"INVALID_STORYBOARD_JSON ({storyboard_path.name}): {exc}"], [], {}
        items = []
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict):
            for key in ("beats", "scenes", "shots", "timeline", "segments", "lines"):
                if isinstance(data.get(key), list):
                    items = data[key]
                    break
        for idx, it in enumerate(items, 1):
            if not isinstance(it, dict):
                continue
            sid = str(it.get("scene_id") or it.get("id") or f"#{idx}")
            # Collect media file references on this beat/shot
            refs = []
            for k in ("media", "file", "asset", "clip", "photo", "video", "image", "media_a", "media_b", "bg", "fg"):
                val = it.get(k)
                if isinstance(val, str) and val.strip():
                    refs.append(Path(val.strip()).name)
                elif isinstance(val, list):
                    for sub in val:
                        if isinstance(sub, str) and sub.strip():
                            refs.append(Path(sub.strip()).name)
            for fname in refs:
                if known_files and fname not in known_files:
                    continue
                usage_counts[fname] += 1
                cs = it.get("clip_start", it.get("src_start", it.get("in_s")))
                ce = it.get("clip_end", it.get("src_end", it.get("out_s")))
                if cs is not None and ce is not None:
                    try:
                        clip_windows[fname].append((float(cs), float(ce), sid))
                    except (TypeError, ValueError):
                        pass
    else:
        # Markdown storyboard: count occurrences of each known media filename
        if known_files:
            for fname in sorted(known_files):
                hits = re.findall(re.escape(fname), raw)
                if hits:
                    usage_counts[fname] = len(hits)
        else:
            for m in re.finditer(r"[\w\-]+\.(?:mp4|mov|webm|mkv|jpg|jpeg|png|webp)\b", raw, re.IGNORECASE):
                usage_counts[m.group(0)] += 1

    for fname, cnt in sorted(usage_counts.items()):
        if cnt > max_uses:
            fails.append(f"REPETITION_LIMIT_EXCEEDED: '{fname}' used {cnt}x (> max {max_uses} allowed in V10.4!)")

    for fname, wins in sorted(clip_windows.items()):
        wins_sorted = sorted(wins, key=lambda x: x[0])
        for i in range(len(wins_sorted) - 1):
            s1, e1, id1 = wins_sorted[i]
            s2, e2, id2 = wins_sorted[i + 1]
            if s2 < e1 - 0.05:
                fails.append(
                    f"OVERLAPPING_CLIP_TIMESTAMP: '{fname}' overlaps between {id1} ({s1:.2f}-{e1:.2f}s) and {id2} ({s2:.2f}-{e2:.2f}s)"
                )

    return fails, warns, dict(usage_counts)


def audit_media_directory(
    media_dir: Path,
    fmt: str = "short",
    storyboard_path: Path | None = None,
    max_uses: int = 2,
) -> dict:
    results = []
    hash_map: dict[str, list[str]] = defaultdict(list)
    for p in sorted(media_dir.iterdir()):
        if not p.is_file() or p.name.startswith("."):
            continue
        ext = p.suffix.lower()
        if ext in IMG_EXTS:
            results.append(audit_image(p))
            hash_map[file_sha256(p)].append(p.name)
        elif ext in VID_EXTS:
            results.append(audit_video(p))
            hash_map[file_sha256(p)].append(p.name)

    n_img = sum(1 for r in results if r["type"] == "image")
    n_vid = sum(1 for r in results if r["type"] == "video")
    n_fail = sum(1 for r in results if r["status"] == "FAIL")
    n_warn = sum(1 for r in results if r["status"] == "WARN")
    n_pass = sum(1 for r in results if r["status"] == "PASS")

    global_fails: list[str] = []
    global_warns: list[str] = []
    # V12.1 SHA-256 Exact Duplicate Media Guard (catches renamed duplicate photos/clips!)
    for digest, fnames in hash_map.items():
        if len(fnames) > 1:
            global_fails.append(f"DUPLICATE_MEDIA_FILES (identical SHA-256 {digest[:10]}): {', '.join(fnames)} — remove duplicates!")
    # Orientation sanity check for Shorts (9:16) vs Long (16:9)
    for r in results:
        w, h = int(r.get("width", 0)), int(r.get("height", 0))
        if fmt == "short" and w > h and h < 1080 and r["status"] != "FAIL":
            r["warns"].append(f"LANDSCAPE_IN_SHORT_LOW_H ({w}x{h} — vertical crop to 1080x1920 will upscale heavily; prefer >=1080px height or portrait)")
            if r["status"] == "PASS":
                r["status"] = "WARN"
                n_pass -= 1
                n_warn += 1
    # V10.3/V10.4 Anti-Repetition Pool Floors (Short: >=6 clips + >=3 photos; Long: >=40 clips + >=15 photos)
    min_clips = 6 if fmt == "short" else 40
    min_photos = 3 if fmt == "short" else 15
    min_assets = 9 if fmt == "short" else 55
    if len(results) < min_assets:
        global_warns.append(f"LOW_ASSET_DIVERSITY ({len(results)} < {min_assets} V10.4 target for {fmt.upper()})")
    if n_vid < min_clips:
        global_warns.append(
            f"BELOW_V104_CLIP_POOL ({n_vid} real HD video clips < {min_clips} V10.4 anti-repetition floor for {fmt.upper()})"
        )
    if n_img < min_photos:
        global_warns.append(
            f"BELOW_V104_PHOTO_POOL ({n_img} distinct HD photos < {min_photos} V10.4 floor for {fmt.upper()})"
        )

    rep_usage: dict = {}
    if storyboard_path:
        known = {r["file"] for r in results}
        rfails, rwarns, rep_usage = audit_repetition(storyboard_path, known, max_uses=max_uses)
        global_fails.extend(rfails)
        global_warns.extend(rwarns)

    total_fails = n_fail + len(global_fails)
    return {
        "tool": "media_curator_v10",
        "version": "10.4",
        "directory": str(media_dir),
        "format": fmt,
        "summary": {
            "total": len(results),
            "images": n_img,
            "videos": n_vid,
            "pass": n_pass,
            "warn": n_warn,
            "fail": n_fail,
            "global_fail": len(global_fails),
            "gate": "PASS" if total_fails == 0 and len(results) > 0 else "FAIL",
        },
        "global_fails": global_fails,
        "global_warns": global_warns,
        "repetition_usage": rep_usage,
        "assets": results,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="V10.4 Real HD Media Quality, Sharpness & Anti-Repetition Gate")
    ap.add_argument("--dir", required=True, help="Directory containing episode real media (photos + video clips)")
    ap.add_argument("--out", help="Optional JSON report path")
    ap.add_argument("--format", choices=["short", "long"], default="short")
    ap.add_argument("--storyboard", "--beats", dest="storyboard", type=Path, help="Optional storyboard (.md or .json) to audit <=2 uses/asset & 0 overlapping clip timestamps")
    ap.add_argument("--max-uses", type=int, default=2, help="Max appearances per asset across entire episode (default: 2)")
    args = ap.parse_args()

    media_dir = Path(args.dir)
    if not media_dir.exists():
        print(f"[ERROR] Media directory not found: {media_dir}", file=sys.stderr)
        return 1

    report = audit_media_directory(media_dir, fmt=args.format, storyboard_path=args.storyboard, max_uses=args.max_uses)
    results = report["assets"]
    s = report["summary"]

    print(f"=== MEDIA CURATOR V10.4 AUDIT: {media_dir} ({args.format.upper()}) ===")
    print(f"Total: {s['total']} ({s['images']} photos, {s['videos']} videos) | PASS={s['pass']} WARN={s['warn']} FAIL={s['fail']} GLOBAL_FAIL={s['global_fail']}")
    for r in results:
        tag = f"[{r['status']}]"
        if r["type"] == "image":
            dims = f"{r.get('width', 0)}x{r.get('height', 0)} sharp={r.get('sharpness', 0)}"
        else:
            dims = f"{r.get('width', 0)}x{r.get('height', 0)} {r.get('fps', 0)}fps {r.get('duration_s', 0)}s"
        print(f"  {tag:6s} {r['file']:36s} {dims}")
        for f in r["fails"]:
            print(f"         FAIL: {f}")
        for w in r["warns"]:
            print(f"         WARN: {w}")
    for gf in report["global_fails"]:
        print(f"  [GLOBAL FAIL] {gf}")
    for gw in report["global_warns"]:
        print(f"  [GLOBAL WARN] {gw}")

    if args.out:
        Path(args.out).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[SAVED] {args.out}")

    return 0 if report["summary"]["gate"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
