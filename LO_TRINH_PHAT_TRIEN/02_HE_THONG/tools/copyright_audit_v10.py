#!/usr/bin/env python3
"""
copyright_audit_v10.py — V10.0 Bulletproof YouTube Copyright & Content-ID Shield (0-VND)
========================================================================================
Directly enforces the Owner V10.0 Mandate (2026-12-14):
  "Đặc biệt phần bản quyền ytb phải rà soát thiệt kĩ, tránh để dính bản quyền không cần thiết."

3-Tier YouTube Commercial Safety Matrix (YPP & AFF Monetization Safe):
  - TIER 1 (SAFE · 0 Attribution Required):
      CC0, Public Domain (PD), Unsplash License, Pexels License, Pixabay Content License
      (Non-Content-ID verified), YouTube Audio Library (No Attribution), Original Studio Production,
      Cloudflare Workers AI / Gemini Image Original Plate.
  - TIER 2 (ALLOWED WITH MANDATORY EXACT ATTRIBUTION):
      CC BY 2.0 / 3.0 / 4.0, CC BY-SA 2.0 / 3.0 / 4.0, YouTube Audio Library (CC BY 4.0),
      Free Music Archive (CC BY), Incompetech (CC BY 4.0).
      HARD REQUIREMENTS for Tier 2:
        (a) Exact real author name (NO placeholders like "Wikimedia Contributor", "Openverse Contributor", "Unknown").
        (b) Exact direct asset URL (NO bare homepage URLs like "https://www.flickr.com/photos/").
        (c) Author credit MUST appear in YouTube Description (`noi_dung_dang_vi.txt`) when `--seo` is passed!
  - TIER 3 (HARD BLOCK — INSTANT FAIL):
      CC BY-NC, CC BY-ND, NC-SA, Non-Commercial, No-Derivatives, All Rights Reserved,
      Editorial Use Only, Getty, Shutterstock, Alamy, iStock, Adobe Stock, Reuters, AP, AFP,
      Fair Use, Copyrighted, Commercial Pop Music, TikTok/YouTube Rip, Content-ID Registered.

Usage:
  python3 02_HE_THONG/tools/copyright_audit_v10.py --credits LICENSES_CREDITS.md [--seo noi_dung_dang_vi.txt] [--emit-credits]
"""
import argparse
import re
import sys
from pathlib import Path

TIER3_BANNED_PATTERNS = [
    r"\bcc\s*by[- ]?nc\b",
    r"\bcc\s*by[- ]?nd\b",
    r"\bnc[- ]?sa\b",
    r"\bnc[- ]?nd\b",
    r"\bnon[- ]?commercial\b",
    r"\bno[- ]?derivatives\b",
    r"\ball\s+rights\s+reserved\b",
    r"\beditorial\s+(use\s+)?only\b",
    r"\bgetty\s*images?\b",
    r"\bshutterstock\b",
    r"\balamy\b",
    r"\bistock\b",
    r"\badobe\s*stock\b",
    r"\breuters\b",
    r"\bassociated\s*press\b",
    r"\bap\s+photo\b",
    r"\bafp\b",
    r"\bfair\s+use\b",
    r"\bcontent[- ]?id\s+registered\b",
    r"\bcopyrighted\b",
    r"\bwatermark(ed)?\b",
    r"\btiktok\s*rip\b",
    r"\byoutube\s*rip\b",
    r"\bshutterstock\.com\b",
    r"\bgettyimages\.com\b",
    r"\bistockphoto\.com\b",
    r"\balamy\.com\b",
    r"\bdreamstime\.com\b",
    r"\b123rf\.com\b",
    r"\bdepositphotos\.com\b",
    r"\bstock\.adobe\.com\b",
    r"\bstoryblocks\.com\b",
    r"\belements\.envato\.com\b",
]

MEDIA_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".mp4", ".mov", ".webm", ".mkv", ".wav", ".mp3", ".m4a"}

TIER1_PATTERNS = [
    r"\bcc0\b",
    r"\bpublic\s*domain\b",
    r"\bpd\b",
    r"\bunsplash\b",
    r"\bpexels\b",
    r"\bpixabay\b",
    r"\byoutube\s+audio\s+library\s*\(no[- ]?attribution(\s+required)?\)",
    r"\boriginal\b",
    r"\broyalty[- ]?free\b",
    r"\bself[- ]?produced\b",
    r"\bin[- ]?house\b",
    r"\bnasa\b",
    r"\blibrary\s+of\s+congress\b",
    r"\bsmithsonian\s+open\s+access\b",
    r"\bsinh\s+nội\s+bộ\b",
    r"\btự\s+sản\s+xuất\b",
    r"\bcloudflare\b",
    r"\bmit\s+license\b",
    r"\bapache\s*2(\.0)?\b",
]

TIER2_PATTERNS = [
    r"\bcc\s*by[- ]?sa\b",
    r"\bcc\s*by\b",
    r"\battribution\b",
    r"\bincompetech\b",
    r"\bkevin\s+macleod\b",
]

PLACEHOLDER_AUTHORS = {
    "wikimedia contributor",
    "openverse contributor",
    "flickr contributor",
    "unknown",
    "n/a",
    "na",
    "none",
    "internet",
    "google",
    "google images",
    "collector",
    "contributor",
    "author",
    "tác giả",
    "-",
    "—",
}

BARE_HOMEPAGE_URLS = {
    "https://www.flickr.com/photos/",
    "https://www.flickr.com/photos",
    "https://flickr.com/photos/",
    "https://commons.wikimedia.org/",
    "https://commons.wikimedia.org",
    "https://openverse.org/",
    "https://pixabay.com/",
    "https://www.pexels.com/",
    "https://unsplash.com/",
}


def clean_md_cell(text: str) -> str:
    t = text.strip()
    t = re.sub(r"`([^`]+)`", r"\1", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = re.sub(r"\*([^*]+)\*", r"\1", t)
    return t.strip()


def extract_urls(text: str) -> list[str]:
    return re.findall(r"https?://[^\s\)\]>\"']+", text)


def classify_license(lic_text: str) -> str:
    low = lic_text.lower()
    for pat in TIER3_BANNED_PATTERNS:
        if re.search(pat, low):
            return "TIER_3_BANNED"
    # Strip explicit "no attribution (required)" phrases before testing TIER2's \battribution\b
    # so Tier-1 sources like "YouTube Audio Library (No Attribution)" or "Pexels (No Attribution)"
    # are NEVER misclassified as TIER_2_CC_BY.
    low_for_tier2 = re.sub(r"\bno[- ]?attribution(\s+required)?\b", "", low)
    for pat in TIER2_PATTERNS:
        if re.search(pat, low_for_tier2):
            return "TIER_2_CC_BY"
    for pat in TIER1_PATTERNS:
        if re.search(pat, low):
            return "TIER_1_SAFE"
    return "UNKNOWN"


def parse_markdown_tables(md_text: str) -> list[dict]:
    """Parse Markdown tables in LICENSES_CREDITS.md into structured asset rows."""
    rows: list[dict] = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            headers = [clean_md_cell(c).lower() for c in line.strip("|").split("|")]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                raw_cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if len(raw_cells) >= 2:
                    row = {"raw_line": lines[i].strip(), "line_no": i + 1}
                    for h, c in zip(headers, raw_cells):
                        row[h] = c
                    rows.append(row)
                i += 1
        else:
            i += 1
    return rows


def find_col(row: dict, keywords: tuple[str, ...]) -> str:
    for k, v in row.items():
        if k in ("raw_line", "line_no"):
            continue
        if any(kw in k for kw in keywords):
            return v
    return ""


def audit_credits_file(
    credits_path: Path,
    seo_path: Path | None = None,
    emit_credits: bool = False,
    media_dir: Path | None = None,
) -> tuple[int, list[str], list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []
    cc_by_credits: list[str] = []

    if not credits_path.exists():
        return 1, [f"MISSING_CREDITS_FILE: {credits_path}"], [], []

    md_text = credits_path.read_text(encoding="utf-8")
    seo_text = seo_path.read_text(encoding="utf-8") if (seo_path and seo_path.exists()) else ""
    seo_low = seo_text.lower()

    # Global banned term scan across entire file
    for pat in TIER3_BANNED_PATTERNS:
        m = re.search(pat, md_text, re.IGNORECASE)
        if m:
            # Ignore if clearly in a "BANNED / CẤM" policy header
            ctx = md_text[max(0, m.start() - 40):min(len(md_text), m.end() + 40)].lower()
            if not any(ok in ctx for ok in ("cấm", "banned", "không dùng", "không ", "no watermark", "watermark-free", "0 ")):
                fails.append(f"BANNED_LICENSE_OR_STOCK_DETECTED: '{m.group(0)}' in {credits_path.name}")

    rows = parse_markdown_tables(md_text)
    if not rows:
        fails.append(f"NO_ASSET_TABLES_FOUND in {credits_path.name}")
        return 1, fails, warns, cc_by_credits

    tier_counts = {"TIER_1_SAFE": 0, "TIER_2_CC_BY": 0, "TIER_3_BANNED": 0, "UNKNOWN": 0}

    for row in rows:
        asset = clean_md_cell(find_col(row, ("tệp", "file", "mã", "thành phần", "asset", "name")) or row.get("raw_line", "")[:40])
        source = find_col(row, ("nguồn", "source", "url", "công cụ"))
        author = clean_md_cell(find_col(row, ("tác giả", "author", "creator")))
        lic = clean_md_cell(find_col(row, ("giấy phép", "license", "licence")))
        line_no = row["line_no"]

        if not lic:
            fails.append(f"L{line_no} [{asset}]: Missing license column value")
            continue

        tier = classify_license(lic)
        tier_counts[tier] += 1

        if tier == "TIER_3_BANNED":
            fails.append(f"L{line_no} [{asset}]: TIER_3 BANNED LICENSE '{lic}' — DO NOT USE ON YOUTUBE!")
        elif tier == "UNKNOWN":
            fails.append(f"L{line_no} [{asset}]: UNVERIFIED LICENSE '{lic}' — must explicitly declare CC0/PD/Pexels/Unsplash/Pixabay/YT Audio Library/CC BY/Original")
        elif tier == "TIER_2_CC_BY":
            urls = extract_urls(source)
            # Check author validity
            if not author or author.lower() in PLACEHOLDER_AUTHORS:
                fails.append(f"L{line_no} [{asset}]: CC-BY requires REAL author name, got placeholder '{author or 'EMPTY'}'!")
            # Check direct URL validity
            if not urls:
                fails.append(f"L{line_no} [{asset}]: CC-BY requires exact direct source URL (none found in '{clean_md_cell(source)}')")
            else:
                for u in urls:
                    if u.rstrip("/") + "/" in BARE_HOMEPAGE_URLS or u in BARE_HOMEPAGE_URLS:
                        fails.append(f"L{line_no} [{asset}]: Bare homepage URL '{u}' is INVALID for CC-BY — log the exact photo/file URL!")

            # Check if author is credited in noi_dung_dang_vi.txt when --seo is supplied
            credit_line = f"- {asset}: {author} ({lic}) — {urls[0] if urls else clean_md_cell(source)}"
            cc_by_credits.append(credit_line)
            if seo_path and seo_text:
                if author and author.lower() not in PLACEHOLDER_AUTHORS:
                    # Check at least the author's main token appears in description
                    author_token = author.split("/")[0].split("(")[0].strip().lower()
                    if len(author_token) >= 3 and author_token not in seo_low:
                        fails.append(f"L{line_no} [{asset}]: CC-BY author '{author}' is MISSING from YouTube description ({seo_path.name})!")

        # Warn on synthetic internal BGM (V10 policy: prefer real royalty-free music!)
        if "bgm" in asset.lower() and ("sinh nội bộ" in source.lower() or "tổng hợp" in source.lower()):
            warns.append(f"L{line_no} [{asset}]: Synthetic internal BGM detected — V10 prefers real royalty-free music (YouTube Audio Library / Incompetech CC BY / Pixabay No-ContentID)!")

    # V12.1 Unlogged-Asset Check: verify 100% of files inside --media-dir appear in LICENSES_CREDITS.md!
    if media_dir and media_dir.exists():
        md_low = md_text.lower()
        for mf in sorted(media_dir.iterdir()):
            if not mf.is_file() or mf.name.startswith("."):
                continue
            if mf.suffix.lower() not in MEDIA_EXTS:
                continue
            if mf.name.lower() not in md_low and mf.stem.lower() not in md_low:
                fails.append(f"UNLOGGED_MEDIA_ASSET: '{mf.name}' exists in {media_dir.name}/ but is MISSING from {credits_path.name}!")

    print(f"=== YOUTUBE COPYRIGHT AUDIT V12.1: {credits_path} ===")
    print(f"Assets audited: {len(rows)} | TIER_1_SAFE={tier_counts['TIER_1_SAFE']} | TIER_2_CC_BY={tier_counts['TIER_2_CC_BY']} | BANNED={tier_counts['TIER_3_BANNED']} | UNKNOWN={tier_counts['UNKNOWN']}")
    for f in fails:
        print(f"  [FAIL] {f}")
    for w in warns:
        print(f"  [WARN] {w}")
    if not fails:
        print("  [PASS] 0 YouTube copyright violations detected!")

    if emit_credits and cc_by_credits:
        print("\n--- AUTO-GENERATED YOUTUBE DESCRIPTION CREDIT BLOCK (paste into noi_dung_dang_vi.txt) ---")
        print("Nguồn tư liệu (CC BY):")
        for c in cc_by_credits:
            print(c)

    return (0 if not fails else 1), fails, warns, cc_by_credits


def main() -> int:
    ap = argparse.ArgumentParser(description="V12.1 YouTube Copyright & Content-ID Shield")
    ap.add_argument("--credits", required=True, help="Path to LICENSES_CREDITS.md")
    ap.add_argument("--seo", help="Optional path to noi_dung_dang_vi.txt to verify CC-BY attribution")
    ap.add_argument("--media-dir", help="Optional media directory to verify all files are logged in LICENSES_CREDITS.md")
    ap.add_argument("--emit-credits", action="store_true", help="Print ready-to-paste CC-BY credit block")
    args = ap.parse_args()

    rc, _, _, _ = audit_credits_file(
        Path(args.credits),
        Path(args.seo) if args.seo else None,
        args.emit_credits,
        Path(args.media_dir) if args.media_dir else None,
    )
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
