#!/usr/bin/env python3
"""
package_delivery_v12.py — V12/V3 Clean 3-File Delivery + Separate Technical/Copyright Vault Packager

Solves the owner's real workflow:
  1. Owner upload folder (`01_KENH/<CODE>_<NAME>/SAN_PHAM_DANG/<EPISODE>/`) contains ONLY the 3 deliverables
     needed to upload to YouTube:
       - `video.mp4`
       - `thumbnail.png` (or `thumbnail_A.png`, `thumbnail_B.png`, `thumbnail_C.png` for Long A/B tests)
       - `noi_dung_dang.txt`
     -> Owner can DELETE this entire episode folder immediately after uploading to YouTube without losing anything!
  2. Technical & Copyright Protection Vault (`04_LUU_TRU/HO_SO_KY_THUAT/<CODE>/<EPISODE>_hoso.zip`, CRC=PASS, <4GB FAT32)
     safely archives ALL legal/technical evidence (`LICENSES_CREDITS.md`, `nguon_claim.md`, `phu_de_vi.srt`, `tts_vi.srt`,
     `audio_audit_v95.md`, `audio_timing_v9.json`, `word_timestamps.json`, `storyboard_vi.md`, `build_meta.json`).

Usage:
  python3 02_HE_THONG/tools/package_delivery_v12.py \
    --channel KH --episode KH_NGAY_020 --format short \
    --video /tmp/build/video_vi.mp4 \
    --thumbnail /tmp/build/thumbnail_vi.png \
    --seo /tmp/build/noi_dung_dang_vi.txt \
    --work-dir /tmp/build
"""
import argparse
import hashlib
import json
import shutil
import sys
import zipfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_DIR = ROOT / "02_HE_THONG"
TOKENS_PATH = SYS_DIR / "config" / "design_tokens.json"
VAULT_ROOT = ROOT / "04_LUU_TRU" / "HO_SO_KY_THUAT"
FAT32_LIMIT = 4 * 1024 ** 3 - 64 * 1024 ** 2

ARCHIVE_PATTERNS = (
    "LICENSES_CREDITS.md",
    "LICENSES_AUTO.md",
    "nguon_claim.md",
    "phu_de_vi.srt",
    "tts_vi.srt",
    "storyboard_vi.md",
    "audio_audit_v95.md",
    "audio_timing_v9.json",
    "word_timestamps.json",
    "layout_boxes.json",
    "noi_dung_dang_vi.txt",
)


def resolve_channel_dir(code: str) -> Path:
    tokens = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    info = tokens["channels"][code.upper()]
    return ROOT / info["dir"]


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_thumbnails(thumbnail_paths: list[Path], fmt: str) -> None:
    """Fast pre-delivery guard: enforce YouTube <= 2.05 MB cap & 9:16 (Short) vs 16:9 (Long) orientation."""
    try:
        from PIL import Image
    except ImportError:
        return
    for tp in thumbnail_paths:
        sz_mb = tp.stat().st_size / (1024 * 1024)
        if sz_mb > 2.05:
            raise ValueError(f"Thumbnail '{tp.name}' exceeds YouTube 2MB limit ({sz_mb:.2f} MB)")
        with Image.open(tp) as im:
            w, h = im.size
        if fmt == "short" and w >= h:
            raise ValueError(f"Thumbnail '{tp.name}' is horizontal ({w}x{h}) for a SHORT — must be 9:16 vertical!")
        if fmt == "long" and h >= w:
            raise ValueError(f"Thumbnail '{tp.name}' is vertical ({w}x{h}) for a LONG — must be 16:9 horizontal!")


def package_episode(
    channel: str,
    episode: str,
    fmt: str,
    video_path: Path,
    thumbnail_paths: list[Path],
    seo_path: Path,
    work_dir: Path | None = None,
    extra_vault_files: list[Path] | None = None,
    srt_path: Path | None = None,
) -> dict:
    ch = channel.upper()
    ch_dir = resolve_channel_dir(ch)

    if not video_path.exists():
        raise FileNotFoundError(f"Missing video file: {video_path}")
    if video_path.stat().st_size > FAT32_LIMIT:
        raise ValueError(f"Video exceeds FAT32 <4GB safety cap: {video_path.stat().st_size} bytes")
    if not seo_path.exists():
        raise FileNotFoundError(f"Missing SEO text file: {seo_path}")
    if not thumbnail_paths:
        raise ValueError("At least 1 thumbnail path is required")
    for tp in thumbnail_paths:
        if not tp.exists():
            raise FileNotFoundError(f"Missing thumbnail file: {tp}")
    validate_thumbnails(thumbnail_paths, fmt)

    # 1. Clean Upload Delivery Folder (owner deletes freely after posting!)
    upload_dir = ch_dir / "SAN_PHAM_DANG" / episode
    if upload_dir.exists():
        shutil.rmtree(upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)

    delivered = []
    shutil.copy2(video_path, upload_dir / "video.mp4")
    delivered.append("video.mp4")

    if len(thumbnail_paths) == 1:
        ext = thumbnail_paths[0].suffix.lower() or ".png"
        tname = f"thumbnail{ext}"
        shutil.copy2(thumbnail_paths[0], upload_dir / tname)
        delivered.append(tname)
    else:
        labels = ["A", "B", "C", "D", "E"]
        for idx, tp in enumerate(thumbnail_paths):
            ext = tp.suffix.lower() or ".png"
            lbl = labels[idx] if idx < len(labels) else str(idx + 1)
            tname = f"thumbnail_{lbl}{ext}"
            shutil.copy2(tp, upload_dir / tname)
            delivered.append(tname)

    shutil.copy2(seo_path, upload_dir / "noi_dung_dang.txt")
    delivered.append("noi_dung_dang.txt")

    # V12.1: Long videos use Soft CC (never burned in) — auto-include phu_de_vi.srt right in SAN_PHAM_DANG!
    resolved_srt = srt_path
    if fmt == "long" and resolved_srt is None and work_dir and work_dir.exists():
        cand = next((p for p in work_dir.rglob("phu_de_vi.srt") if p.is_file()), None)
        resolved_srt = cand
    if fmt == "long" and resolved_srt and resolved_srt.exists():
        shutil.copy2(resolved_srt, upload_dir / "phu_de_vi.srt")
        delivered.append("phu_de_vi.srt")

    # Strict verification: ONLY the expected upload files exist inside SAN_PHAM_DANG/<EP>/
    actual_files = sorted(p.name for p in upload_dir.iterdir() if p.is_file())
    if set(actual_files) != set(delivered):
        raise RuntimeError(f"Unexpected stray files in upload folder: {actual_files}")

    # 2. Permanent Copyright & Technical Vault (`04_LUU_TRU/HO_SO_KY_THUAT/<CODE>/<EP>_hoso.zip`)
    vault_dir = VAULT_ROOT / ch
    vault_dir.mkdir(parents=True, exist_ok=True)
    vault_zip = vault_dir / f"{episode}_hoso.zip"

    vault_sources: dict[str, Path] = {}
    if work_dir and work_dir.exists():
        for pat in ARCHIVE_PATTERNS:
            for p in work_dir.rglob(pat):
                if p.is_file():
                    vault_sources[p.name] = p
        # Also include any .json script files inside work_dir top level
        for p in work_dir.glob("*.json"):
            if p.is_file() and p.stat().st_size < 5 * 1024 * 1024:
                vault_sources.setdefault(p.name, p)
    for ef in (extra_vault_files or []):
        if ef.exists() and ef.is_file():
            vault_sources[ef.name] = ef
    vault_sources.setdefault("noi_dung_dang_vi.txt", seo_path)

    build_meta = {
        "version": "12.1-V3",
        "channel": ch,
        "episode": episode,
        "format": fmt,
        "packaged_at": datetime.now().isoformat(timespec="seconds"),
        "upload_dir": str(upload_dir.relative_to(ROOT)),
        "delivered_files": delivered,
        "video_size_mb": round(video_path.stat().st_size / (1024 * 1024), 2),
        "video_sha256": file_sha256(video_path),
        "archived_technical_files": sorted(vault_sources.keys()),
    }

    with zipfile.ZipFile(vault_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for arcname, src in sorted(vault_sources.items()):
            zf.write(src, arcname=f"{episode}/{arcname}")
        zf.writestr(f"{episode}/build_meta.json", json.dumps(build_meta, ensure_ascii=False, indent=2) + "\n")

    # Verify CRC=PASS on vault archive
    with zipfile.ZipFile(vault_zip, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"Vault ZIP CRC failed on {bad}")

    # Append/update vault index markdown
    idx_md = vault_dir / "INDEX_HO_SO.md"
    if not idx_md.exists():
        idx_md.write_text(
            f"# KHO HỒ SƠ KỸ THUẬT & BẢN QUYỀN — KÊNH {ch}\n\n"
            "> Lưu toàn bộ bằng chứng bản quyền (`LICENSES_CREDITS.md`), nguồn kiểm chứng (`nguon_claim.md`), phụ đề & thông số kỹ thuật.\n"
            "> Chủ kênh có thể xóa thoải mái thư mục `SAN_PHAM_DANG/<MA_TAP>/` sau khi đăng YouTube mà kho bảo vệ này vẫn nguyên vẹn.\n\n"
            "| Mã tập | Định dạng | Ngày đóng gói | Video (MB) | Hồ sơ ZIP (CRC=PASS) | Số tệp kỹ thuật |\n"
            "|---|---|---|---:|---|---:|\n",
            encoding="utf-8",
        )
    lines = idx_md.read_text(encoding="utf-8").splitlines()
    lines = [ln for ln in lines if not ln.startswith(f"| `{episode}` |")]
    lines.append(
        f"| `{episode}` | {fmt.upper()} | {build_meta['packaged_at'][:10]} | {build_meta['video_size_mb']:.1f} "
        f"| `{vault_zip.name}` | {len(vault_sources) + 1} |"
    )
    idx_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return {
        "upload_dir": str(upload_dir),
        "delivered_files": delivered,
        "vault_zip": str(vault_zip),
        "vault_files_count": len(vault_sources) + 1,
        "crc": "PASS",
    }


def main():
    ap = argparse.ArgumentParser(description="V12/V3 Clean 3-File Upload Packager + Separate Technical Vault")
    ap.add_argument("--channel", required=True, help="Channel code (KH, LS, SH, LK, TC, TT, SA, TN, QL, MB)")
    ap.add_argument("--episode", required=True, help="Episode ID (e.g. KH_NGAY_020)")
    ap.add_argument("--format", choices=["short", "long"], default="short")
    ap.add_argument("--video", type=Path, required=True, help="Final rendered MP4")
    ap.add_argument("--thumbnail", required=True, help="Thumbnail PNG path (comma-separated for 3 A/B Long thumbs)")
    ap.add_argument("--seo", type=Path, required=True, help="noi_dung_dang_vi.txt")
    ap.add_argument("--srt", type=Path, default=None, help="Optional Soft CC phu_de_vi.srt (auto-included in SAN_PHAM_DANG for Long)")
    ap.add_argument("--work-dir", type=Path, default=None, help="Directory holding technical/copyright files to archive")
    args = ap.parse_args()

    thumbs = [Path(p.strip()) for p in args.thumbnail.split(",") if p.strip()]
    res = package_episode(
        channel=args.channel,
        episode=args.episode,
        fmt=args.format,
        video_path=args.video,
        thumbnail_paths=thumbs,
        seo_path=args.seo,
        work_dir=args.work_dir,
        srt_path=args.srt,
    )
    print(f"[DELIVERY V12 OK] Upload folder (3-file clean): {res['upload_dir']}")
    print(f"  -> Files: {', '.join(res['delivered_files'])}")
    print(f"[VAULT V12 OK]    Technical/Copyright archive : {res['vault_zip']} ({res['vault_files_count']} files · CRC={res['crc']})")


if __name__ == "__main__":
    main()
