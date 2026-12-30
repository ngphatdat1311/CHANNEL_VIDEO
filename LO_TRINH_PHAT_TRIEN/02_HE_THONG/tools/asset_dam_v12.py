#!/usr/bin/env python3
"""
asset_dam_v12.py — V12.0 Local SQLite Digital Asset Management (DAM) for 10 Parallel Channels

Features:
  - Stored at `02_HE_THONG/state_per_channel/asset_dam_v12.sqlite` (`PRAGMA journal_mode=DELETE` for 100% FAT32 safety!).
  - Indexes ALL copyright-verified assets across `meme_library/` (emoji_3d, stickers_v11, reaction_clips) and `audio_library/` (bgm, foley).
  - Auto-tags cultural region (`VN`, `SEA`, `ASIA`, `NEUTRAL_MACRO`, `WEST`) and lighting (`DAY`, `NIGHT`, `WARM_STUDIO`, `NEUTRAL`).
  - Integrates directly with V12 Cross-Channel Cooldown (`asset_cooldown_v11.py`) so `--query --vietnam-first` automatically excludes WEST mismatches AND any asset on intra/cross-channel cooldown!

Usage:
  python3 02_HE_THONG/tools/asset_dam_v12.py --sync
  python3 02_HE_THONG/tools/asset_dam_v12.py --stats
  python3 02_HE_THONG/tools/asset_dam_v12.py --query --channel MB --kind bgm --vietnam-first --limit 8
  python3 02_HE_THONG/tools/asset_dam_v12.py --query --channel TC --kind reaction --tags money,shock --vietnam-first
"""
import argparse
import json
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_DIR = ROOT / "02_HE_THONG"
STATE_DIR = SYS_DIR / "state_per_channel"
DB_PATH = STATE_DIR / "asset_dam_v12.sqlite"
MEME_MANIFEST = SYS_DIR / "meme_library" / "manifest.json"
AUDIO_MANIFEST = SYS_DIR / "audio_library" / "manifest.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from asset_cooldown_v11 import get_cross_channel_recent, get_recent

# Known Western-person stock memes that clash on Vietnam-First lifestyle channels (MB, TC, SH, KH)
WEST_REACTION_HINTS = (
    "woman_shock", "girl_shock", "man_think", "black_man", "beard", "blonde",
    "curly_hair", "surprised_woman", "shocked_woman", "laughing_woman", "happy_man",
    "confused_man", "facepalm_man", "thinking_man", "western", "dubai", "new_york",
)
ASIA_VN_HINTS = ("vietnam", "viet", "hanoi", "saigon", "asian", "asia", "pho", "ao_dai", "banh")
NIGHT_HINTS = ("night", "dark", "moon", "storm", "fire", "lightning", "deep_sea", "space")
WARM_HINTS = ("warm", "sun", "kinfolk", "coffee", "paper", "pastel", "cozy", "acoustic", "calm", "soft")


def infer_region(asset_id: str, label: str, tags: list[str], kind: str) -> str:
    if kind in ("bgm", "foley", "emoji_3d", "sticker"):
        return "NEUTRAL_MACRO"
    hay = f"{asset_id} {label} {' '.join(tags)}".lower()
    if any(h in hay for h in ASIA_VN_HINTS):
        return "VN"
    if any(h in hay for h in WEST_REACTION_HINTS):
        return "WEST"
    if any(h in hay for h in ("cat", "dog", "animal", "clock", "money", "fire", "water", "crowd", "clue", "detective", "fan", "summer", "ice")):
        return "NEUTRAL_MACRO"
    return "NEUTRAL_MACRO"


def infer_lighting(asset_id: str, label: str, tags: list[str], mood: str) -> str:
    hay = f"{asset_id} {label} {' '.join(tags)} {mood}".lower()
    if any(h in hay for h in NIGHT_HINTS):
        return "NIGHT"
    if any(h in hay for h in WARM_HINTS):
        return "WARM_STUDIO"
    return "NEUTRAL"


def connect_db() -> sqlite3.Connection:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute("PRAGMA journal_mode=DELETE;")  # 100% safe on FAT32 USB drives
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS assets (
            id TEXT PRIMARY KEY,
            kind TEXT NOT NULL,
            channel_scope TEXT NOT NULL,
            rel_path TEXT NOT NULL,
            label_vi TEXT DEFAULT '',
            region TEXT DEFAULT 'NEUTRAL_MACRO',
            lighting TEXT DEFAULT 'NEUTRAL',
            mood TEXT DEFAULT '',
            tags TEXT DEFAULT '',
            dims TEXT DEFAULT '',
            tier TEXT DEFAULT 'TIER_1_SAFE',
            author TEXT DEFAULT '',
            license TEXT DEFAULT '',
            url TEXT DEFAULT '',
            updated_at TEXT DEFAULT ''
        )
        """
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_assets_kind_region ON assets(kind, region)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_assets_channel ON assets(channel_scope)")
    return conn


def sync_dam() -> dict:
    conn = connect_db()
    now = datetime.now().isoformat(timespec="seconds")
    rows = []

    if MEME_MANIFEST.exists():
        mm = json.loads(MEME_MANIFEST.read_text(encoding="utf-8"))
        for e in mm.get("emoji_3d", []):
            rel = f"meme_library/{e['file']}"
            if not (SYS_DIR / rel).exists():
                continue
            ch_scope = ",".join(e.get("channels", [])) or "ALL"
            tags = [e.get("category", "")]
            rows.append((
                e["id"], "emoji_3d", ch_scope, rel,
                e.get("label_vi", ""), "NEUTRAL_MACRO", "NEUTRAL", e.get("category", ""),
                ",".join(t for t in tags if t), "256x256",
                e.get("tier", "TIER_1_SAFE"), e.get("author", "Microsoft Fluent Emoji"),
                e.get("license", "MIT"), e.get("url", ""), now,
            ))
        for s in mm.get("stickers_v11", []):
            rel = f"meme_library/{s['file']}"
            if not (SYS_DIR / rel).exists():
                continue
            ch = str(s.get("channel", "ALL")).upper()
            tags = s.get("tags") or [ch.lower(), "sticker"]
            rows.append((
                s["id"], "sticker", ch, rel,
                s.get("label_vi", ""), "VN", "NEUTRAL", s.get("mood", ""),
                ",".join(tags), s.get("dims", "512x256"),
                s.get("tier", "TIER_1_SAFE"), s.get("author", "Original Studio Production"),
                s.get("license", "Original + MIT"), s.get("url", ""), now,
            ))
        for r in mm.get("reaction_clips", []):
            rel = f"meme_library/{r['file']}"
            if not (SYS_DIR / rel).exists():
                continue
            ch_scope = ",".join(r.get("channels", [])) or "ALL"
            tags = r.get("tags", [])
            region = r.get("region") or infer_region(r["id"], r.get("label_vi", ""), tags, "reaction")
            lighting = infer_lighting(r["id"], r.get("label_vi", ""), tags, "")
            rows.append((
                r["id"], "reaction", ch_scope, rel,
                r.get("label_vi", ""), region, lighting, r.get("media_type", "video"),
                ",".join(tags), r.get("dims", ""),
                r.get("tier", "TIER_1_SAFE"), r.get("author", ""),
                r.get("license", ""), r.get("url", ""), now,
            ))

    if AUDIO_MANIFEST.exists():
        am = json.loads(AUDIO_MANIFEST.read_text(encoding="utf-8"))
        for b in am.get("bgm", []):
            rel = f"audio_library/{b['file']}"
            if not (SYS_DIR / rel).exists():
                continue
            ch_scope = ",".join(b.get("channels", [])) or "ALL"
            mood = b.get("mood", "")
            tags = b.get("tags") or [mood]
            rows.append((
                b["id"], "bgm", ch_scope, rel,
                b.get("label_vi", b["id"]), "NEUTRAL_MACRO",
                infer_lighting(b["id"], "", tags, mood), mood,
                ",".join(t for t in tags if t), "48kHz",
                b.get("tier", "TIER_2_CC_BY"), b.get("author", ""),
                b.get("license", ""), b.get("url", ""), now,
            ))
        for f in am.get("foley", []):
            rel = f"audio_library/{f['file']}"
            if not (SYS_DIR / rel).exists():
                continue
            ch_scope = ",".join(f.get("channels", [])) or "ALL"
            mood = f.get("mood", "")
            tags = f.get("tags") or [mood]
            rows.append((
                f["id"], "foley", ch_scope, rel,
                f.get("label_vi", f["id"]), "NEUTRAL_MACRO", "NEUTRAL", mood,
                ",".join(t for t in tags if t), "48kHz",
                f.get("tier", "TIER_1_SAFE"), f.get("author", ""),
                f.get("license", ""), f.get("url", ""), now,
            ))

    with conn:
        conn.execute("DELETE FROM assets")
        conn.executemany(
            """
            INSERT OR REPLACE INTO assets
            (id, kind, channel_scope, rel_path, label_vi, region, lighting, mood, tags, dims, tier, author, license, url, updated_at)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            rows,
        )

    counts = dict(conn.execute("SELECT kind, COUNT(*) FROM assets GROUP BY kind").fetchall())
    conn.close()
    return {"total": len(rows), "counts": counts}


SLAPSTICK_BGM_IDS = {
    "bgm_curious_sneaky_snitch",
    "bgm_tiktok_monkeys_spinning",
    "bgm_tiktok_scheming_weasel",
    "bgm_tiktok_run_amok",
    "bgm_warm_carefree",
    "bgm_kinfolk_easy_lemon",
    "bgm_tiktok_local_forecast",
}


def query_dam(
    channel: str,
    kind: str,
    tags: list[str],
    vietnam_first: bool = True,
    limit: int = 12,
    respect_cooldown: bool = True,
    tone: str = "neutral",
) -> list[dict]:
    if not DB_PATH.exists():
        sync_dam()
    conn = connect_db()
    conn.row_factory = sqlite3.Row
    ch = channel.upper()

    blocked = set()
    if respect_cooldown:
        intra = get_recent(None, ch, "", window=3)
        cross = get_cross_channel_recent(ch, cross_window=2)
        blocked = {a for e in intra for a in e.get("assets", [])} | set(cross.keys())

    sql = "SELECT * FROM assets WHERE kind = ?"
    params: list = [kind]
    if vietnam_first:
        sql += " AND region != 'WEST'"
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()

    want = {t.strip().lower() for t in tags if t.strip()}
    scored = []
    for r in rows:
        if r["id"] in blocked:
            continue
        if kind == "bgm" and tone == "serious" and r["id"] in SLAPSTICK_BGM_IDS:
            continue
        scopes = {s.strip().upper() for s in r["channel_scope"].split(",") if s.strip()}
        if kind == "sticker" and ch not in scopes:
            continue
        score = 0
        if ch in scopes:
            score += 4
        elif "ALL" in scopes:
            score += 1
        rtags = {t.strip().lower() for t in (r["tags"] + "," + r["mood"]).split(",") if t.strip()}
        score += len(rtags & want) * 4
        if vietnam_first and r["region"] in ("VN", "SEA", "ASIA"):
            score += 3
        if r["tier"] == "TIER_1_SAFE":
            score += 1
        scored.append((score, r))

    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    return [r for _, r in scored[:limit]]


def print_stats():
    if not DB_PATH.exists():
        sync_dam()
    conn = connect_db()
    print(f"=== V12.0 SQLITE ASSET DAM STATS ({DB_PATH.name}) ===")
    total = conn.execute("SELECT COUNT(*) FROM assets").fetchone()[0]
    print(f"Total indexed copyright-safe assets: {total}")
    for kind, cnt in conn.execute("SELECT kind, COUNT(*) FROM assets GROUP BY kind ORDER BY kind"):
        print(f"  - {kind:10s}: {cnt}")
    print("\nBy Region:")
    for reg, cnt in conn.execute("SELECT region, COUNT(*) AS cnt FROM assets GROUP BY region ORDER BY cnt DESC"):
        print(f"  - {reg:15s}: {cnt}")
    print("\nStickers per channel:")
    for ch, cnt in conn.execute("SELECT channel_scope, COUNT(*) FROM assets WHERE kind='sticker' GROUP BY channel_scope ORDER BY channel_scope"):
        print(f"  - {ch:4s}: {cnt} stickers")
    conn.close()


def main():
    ap = argparse.ArgumentParser(description="V12.0 Local SQLite Asset DAM")
    ap.add_argument("--sync", action="store_true", help="Re-index meme_library & audio_library into SQLite DAM")
    ap.add_argument("--stats", action="store_true", help="Show DAM inventory stats")
    ap.add_argument("--query", action="store_true", help="Query fresh cooldown-safe assets")
    ap.add_argument("--channel", default="KH")
    ap.add_argument("--kind", choices=["bgm", "foley", "reaction", "sticker", "emoji_3d"], default="bgm")
    ap.add_argument("--tags", default="")
    ap.add_argument("--vietnam-first", action="store_true", default=True)
    ap.add_argument("--include-west", action="store_true", help="Allow WEST assets (overrides --vietnam-first)")
    ap.add_argument("--tone", choices=["neutral", "serious", "playful"], default="neutral", help="Tone filter for BGM queries")
    ap.add_argument("--limit", type=int, default=12)
    args = ap.parse_args()

    if args.sync:
        info = sync_dam()
        print(f"[DAM V12 SYNC OK] Indexed {info['total']} assets -> {DB_PATH} | {info['counts']}")
    if args.stats:
        print_stats()
    if args.query:
        vn_first = not args.include_west
        res = query_dam(args.channel, args.kind, args.tags.split(","), vietnam_first=vn_first, limit=args.limit, tone=args.tone)
        print(f"=== DAM QUERY ({args.channel} · {args.kind} · vn_first={vn_first} · {len(res)} results) ===")
        for r in res:
            print(f"  - {r['id']:32s} | reg={r['region']:13s} | mood={r['mood']:16s} | {r['label_vi']} ({r['rel_path']})")
    if not any([args.sync, args.stats, args.query]):
        ap.print_help()


if __name__ == "__main__":
    main()
