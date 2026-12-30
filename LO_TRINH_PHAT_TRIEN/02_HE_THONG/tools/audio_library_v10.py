#!/usr/bin/env python3
"""
audio_library_v10.py — V10.0 Free Royalty-Free BGM & Real CC0 Foley Manager (0-VND · Zero Content-ID)
=====================================================================================================
Manages the curated local audio library at `02_HE_THONG/audio_library/{bgm,foley}/` backed by
`02_HE_THONG/audio_library/manifest.json` and `02_HE_THONG/config/audio_mood_catalog.json`.

Capabilities:
  1. `--init`          : Initialize `02_HE_THONG/audio_library/{bgm,foley}/` + `manifest.json` cleanly.
  2. `--recommend KH`  : Show mood-matched free BGM & Foley guidance for a channel (or all 10 channels).
  3. `--register ...`  : Normalize any downloaded free BGM/Foley track to 48 kHz stereo WAV/MP3 and
                         register its exact source URL, author, license tier, and mood into `manifest.json`.
  4. `--list`          : List all locally cached, copyright-verified BGM & Foley assets.

Usage:
  python3 02_HE_THONG/tools/audio_library_v10.py --init
  python3 02_HE_THONG/tools/audio_library_v10.py --recommend KH
  python3 02_HE_THONG/tools/audio_library_v10.py --list
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

SYS_DIR = Path(__file__).resolve().parents[1]
LIB_DIR = SYS_DIR / "audio_library"
BGM_DIR = LIB_DIR / "bgm"
FOLEY_DIR = LIB_DIR / "foley"
MANIFEST_PATH = LIB_DIR / "manifest.json"
CATALOG_PATH = SYS_DIR / "config" / "audio_mood_catalog.json"

ALLOWED_TIERS = {"TIER_1_SAFE", "TIER_2_CC_BY"}


def load_catalog() -> dict:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def init_library() -> None:
    BGM_DIR.mkdir(parents=True, exist_ok=True)
    FOLEY_DIR.mkdir(parents=True, exist_ok=True)
    if not MANIFEST_PATH.exists():
        manifest = {
            "version": "10.0",
            "policy": "Only TIER_1_SAFE (CC0 / PD / YouTube Audio Library No-Attribution / Pixabay Non-ContentID) and TIER_2_CC_BY (with exact author + URL) allowed.",
            "bgm": [],
            "foley": [],
        }
        MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme = LIB_DIR / "README.md"
    if not readme.exists():
        readme.write_text(
            "# THƯ VIỆN NHẠC NỀN (BGM) & FOLEY MIỄN BẢN QUYỀN — CHUẨN V10.0\n\n"
            "- `bgm/`: Nhạc nền miễn phí (ưu tiên **YouTube Audio Library — No Attribution Required**, **Incompetech CC BY 4.0**, **Pixabay Non-ContentID**).\n"
            "- `foley/`: Tiếng động đời thật thu âm chuẩn **CC0 / Public Domain** (màn trập máy ảnh, xé giấy, nước sôi, mưa gió, giao thông, mở cửa, gõ phím...).\n"
            "- `manifest.json`: Sổ cái bản quyền tự động kiểm bởi `copyright_audit_v10.py`.\n\n"
            "Đăng ký file mới (tự chuẩn hóa 48 kHz stereo):\n"
            "```bash\n"
            "python3 02_HE_THONG/tools/audio_library_v10.py --register bgm --file /path/to/track.mp3 \\\n"
            "  --id bgm_curious_01 --mood curious_upbeat --author \"YouTube Audio Library\" \\\n"
            "  --license \"YouTube Audio Library (No Attribution)\" --tier TIER_1_SAFE --url \"https://studio.youtube.com/\"\n"
            "```\n",
            encoding="utf-8",
        )
    print(f"[OK] Audio library initialized at {LIB_DIR}")


def recommend(channel: str) -> None:
    cat = load_catalog()
    ch = channel.upper()
    print(f"=== V10.0 FREE AUDIO & MOOD RECOMMENDATIONS FOR CHANNEL: {ch} ===")
    matched = False
    for mood_id, info in cat["mood_profiles"].items():
        if ch == "ALL" or ch in info["channels"]:
            matched = True
            print(f"\n[{mood_id}] {info['label_vi']}")
            print(f"  Channels : {', '.join(info['channels'])}")
            print(f"  BPM      : {info['bpm_range'][0]}-{info['bpm_range'][1]} BPM | Speech Ducking: {info['ducking_db']} dB")
            print(f"  YT Audio : {', '.join(info['yt_audio_library_keywords'])}")
            print(f"  CC-BY 4.0: {', '.join(info['kevin_macleod_picks'])} (Incompetech / Kevin MacLeod)")
    if not matched:
        print(f"[WARN] No mood profile matched channel '{ch}'.")


def register_track(args: argparse.Namespace) -> int:
    init_library()
    if args.tier not in ALLOWED_TIERS:
        print(f"[FAIL] Tier must be one of {sorted(ALLOWED_TIERS)}, got '{args.tier}'", file=sys.stderr)
        return 1
    src = Path(args.file)
    if not src.exists():
        print(f"[FAIL] Source audio file not found: {src}", file=sys.stderr)
        return 1

    kind = args.register
    out_dir = BGM_DIR if kind == "bgm" else FOLEY_DIR
    if kind == "bgm":
        out_file = out_dir / f"{args.id}.mp3"
        cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(src), "-ar", "48000", "-ac", "2", "-c:a", "libmp3lame", "-b:a", "256k", str(out_file)]
    else:
        out_file = out_dir / f"{args.id}.wav"
        cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(src), "-ar", "48000", "-ac", "2", str(out_file)]

    subprocess.run(cmd, check=True)

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    entries = [e for e in manifest[kind] if e.get("id") != args.id]
    entries.append({
        "id": args.id,
        "file": f"{kind}/{out_file.name}",
        "mood": args.mood,
        "author": args.author,
        "license": args.license,
        "tier": args.tier,
        "url": args.url,
    })
    manifest[kind] = entries
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Registered {kind} '{args.id}' -> {out_file} ({out_file.stat().st_size//1024} KB · {args.tier})")
    return 0


def compress_existing_bgm() -> int:
    """Convert bulky uncompressed BGM WAVs into transparent 48 kHz 256 kbps MP3s (~85% USB space savings)."""
    init_library()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    saved_bytes = 0
    converted = 0
    for entry in manifest.get("bgm", []):
        rel = entry.get("file", "")
        if not rel.lower().endswith(".wav"):
            continue
        wav_p = LIB_DIR / rel
        if not wav_p.exists():
            continue
        mp3_p = wav_p.with_suffix(".mp3")
        old_sz = wav_p.stat().st_size
        subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(wav_p), "-ar", "48000", "-ac", "2", "-c:a", "libmp3lame", "-b:a", "256k", str(mp3_p)],
            check=True,
        )
        new_sz = mp3_p.stat().st_size
        assert new_sz > 16_000, f"Encoded MP3 too small: {mp3_p}"
        wav_p.unlink()
        entry["file"] = str(mp3_p.relative_to(LIB_DIR))
        saved_bytes += max(0, old_sz - new_sz)
        converted += 1
        print(f"  [COMPRESSED] {wav_p.name} ({old_sz/(1024*1024):.1f} MB) -> {mp3_p.name} ({new_sz/(1024*1024):.1f} MB)")
    manifest["version"] = "10.4"
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[DONE] Compressed {converted} BGM WAV(s), saved {saved_bytes/(1024*1024):.1f} MB on disk!")
    return 0


SLAPSTICK_BGM_IDS = {
    "bgm_curious_sneaky_snitch",
    "bgm_tiktok_monkeys_spinning",
    "bgm_tiktok_scheming_weasel",
    "bgm_tiktok_run_amok",
    "bgm_warm_carefree",
    "bgm_kinfolk_easy_lemon",
    "bgm_tiktok_local_forecast",
}


def pick_for_channel(channel: str, count: int = 2, tone: str = "neutral") -> int:
    """V12.1 Cooldown- & Tone-Aware Rotating BGM Pick: blocks slapstick tracks on serious/disaster topics!"""
    cat = load_catalog()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    ch = channel.upper()
    moods = [m for m, info in cat["mood_profiles"].items() if ch in info["channels"]]

    blocked = set()
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from asset_cooldown_v11 import get_recent, get_cross_channel_recent
        intra = get_recent(None, ch, "", window=3)
        cross = get_cross_channel_recent(ch, cross_window=2)
        blocked = {a for e in intra for a in e.get("assets", [])} | set(cross.keys())
    except Exception:
        pass

    scored = []
    for b in manifest.get("bgm", []):
        if not (LIB_DIR / b["file"]).exists():
            continue
        if tone == "serious" and (b["id"] in SLAPSTICK_BGM_IDS or "tiktok_playful" in str(b.get("mood", "")) or "tiktok_high_energy" in str(b.get("mood", ""))):
            continue
        sc = 0
        if ch in (b.get("channels") or []):
            sc += 5
        if b.get("mood") in moods:
            sc += 3
        if tone == "serious" and any(k in b["id"] or k in str(b.get("mood", "")) for k in ("doc_", "mystery", "archival", "editorial", "tech_clean")):
            sc += 3
        elif tone == "playful" and b["id"] in SLAPSTICK_BGM_IDS:
            sc += 2
        if b["id"] in blocked:
            sc -= 10
        scored.append((sc, b))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    picked = [b for _, b in scored[:max(1, count)]]
    print(f"=== V12.1 ROTATING BGM PICK FOR {ch} (tone={tone} · blocked_by_cooldown={len(blocked)}) ===")
    for b in picked:
        print(f"  - {b['id']} | mood={b['mood']} | path={LIB_DIR / b['file']} | {b['tier']}")
    print("\n--- Ready-to-paste LICENSES_CREDITS.md rows ---")
    for b in picked:
        print(f"| `{Path(b['file']).name}` | [{b['id']}]({b['url']}) | {b['author']} | **{b['license']}** | BGM ({b['mood']}) |")
    cc_by = [b for b in picked if b.get("tier") == "TIER_2_CC_BY"]
    if cc_by:
        print("\n--- Ready-to-paste noi_dung_dang_vi.txt CC-BY credit ---")
        for b in cc_by:
            print(f"- Nhạc nền: {b['author']} ({b['license']}) — {b['url']}")
    return 0


def pick_foley(query: str, count: int = 5) -> int:
    """Search & pick from the 38 local copyright-verified CC0 Foley stems + emit LICENSES_CREDITS.md rows."""
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    q = query.strip().lower()
    matches = []
    for f in manifest.get("foley", []):
        if not (LIB_DIR / f["file"]).exists():
            continue
        hay = f"{f['id']} {f.get('mood', '')} {f.get('file', '')}".lower()
        if q in ("all", "*") or q in hay:
            matches.append(f)
    picked = matches[:max(1, count)]
    print(f"=== V12.1 REAL CC0 FOLEY PICK (query='{query}' · matched={len(matches)}) ===")
    for f in picked:
        print(f"  - {f['id']:32s} | mood={f.get('mood',''):18s} | path={LIB_DIR / f['file']}")
    if picked:
        print("\n--- Ready-to-paste LICENSES_CREDITS.md rows ---")
        for f in picked:
            print(f"| `{Path(f['file']).name}` | [{f['id']}]({f['url']}) | {f['author']} | **{f['license']}** | Foley ({f.get('mood','')}) |")
    return 0


def list_tracks() -> None:
    init_library()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    print(f"=== LOCAL COPYRIGHT-VERIFIED AUDIO LIBRARY ({LIB_DIR}) ===")
    for kind in ("bgm", "foley"):
        items = manifest.get(kind, [])
        print(f"\n[{kind.upper()}] ({len(items)} tracks)")
        if not items:
            print("  (empty — add tracks with --register or download CC0/YT Audio Library stems)")
        for it in items:
            print(f"  - {it['id']:24s} | {it['mood']:18s} | {it['tier']:12s} | {it['author']} ({it['license']})")


def main() -> int:
    ap = argparse.ArgumentParser(description="V10.4 Free Royalty-Free BGM & Real CC0 Foley Manager")
    ap.add_argument("--init", action="store_true", help="Initialize local audio library structure")
    ap.add_argument("--recommend", help="Show mood-matched free BGM guidance for channel code (e.g. KH or ALL)")
    ap.add_argument("--pick", help="Pick mood-matched rotating local BGM track(s) + emit credit lines for channel code")
    ap.add_argument("--tone", choices=["neutral", "serious", "playful"], default="neutral", help="Episode tone filter for --pick (serious blocks slapstick BGM per V12 Law 7)")
    ap.add_argument("--pick-foley", help="Search & pick local CC0 Foley stems by keyword/mood (e.g. 'finance', 'shutter', 'all')")
    ap.add_argument("--count", type=int, default=2, help="Number of rotating BGM/Foley tracks for --pick/--pick-foley (default: 2)")
    ap.add_argument("--compress-existing", action="store_true", help="Convert uncompressed BGM WAVs to 48kHz 256kbps MP3s")
    ap.add_argument("--list", action="store_true", help="List all registered local BGM & Foley tracks")
    ap.add_argument("--register", choices=["bgm", "foley"], help="Register and normalize a free audio track")
    ap.add_argument("--file", help="Source audio file for --register")
    ap.add_argument("--id", help="Unique track ID for --register")
    ap.add_argument("--mood", default="curious_upbeat", help="Mood or foley category")
    ap.add_argument("--author", default="", help="Exact author name")
    ap.add_argument("--license", default="", help="Exact license string")
    ap.add_argument("--tier", default="TIER_1_SAFE", help="TIER_1_SAFE or TIER_2_CC_BY")
    ap.add_argument("--url", default="", help="Exact source URL")
    args = ap.parse_args()

    if args.init:
        init_library()
        return 0
    if args.compress_existing:
        return compress_existing_bgm()
    if args.recommend:
        recommend(args.recommend)
        return 0
    if args.pick:
        return pick_for_channel(args.pick, count=args.count, tone=args.tone)
    if args.pick_foley:
        return pick_foley(args.pick_foley, count=max(args.count, 5))
    if args.register:
        if not (args.file and args.id and args.author and args.license and args.url):
            print("[FAIL] --register requires --file, --id, --author, --license, --url", file=sys.stderr)
            return 1
        return register_track(args)
    if args.list:
        list_tracks()
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
