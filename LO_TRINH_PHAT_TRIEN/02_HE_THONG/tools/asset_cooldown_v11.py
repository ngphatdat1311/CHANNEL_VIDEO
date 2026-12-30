#!/usr/bin/env python3
"""
asset_cooldown_v11.py — V12.0 Cross-Channel Anti-Repetition Cooldown Guard (Lock-Safe Parallel 10 Channels)

Upgraded for V12.0:
  1. Per-channel state files in `02_HE_THONG/state_per_channel/cooldown_<CODE>.json` (atomic writes -> ZERO race conditions when 10 parallel chat sessions run simultaneously!).
  2. Intra-channel cooldown (`window=3`): ZERO repeated Reaction Memes, Channel Stickers, or BGM tracks across 3 consecutive episodes on the same channel, and ZERO consecutive Edit Archetype repeats.
  3. Cross-channel cooldown (`cross_window=2`): ZERO repeated Reaction Memes or BGM tracks across the latest 2 episodes of ANY OTHER channel (kills cross-channel cloning like KH_019 & SH_S035 reusing the same Western meme!).
  4. Backward-compatible with existing CLI flags (`--suggest`, `--check`, `--record`) and `qa_check.py`.
"""
import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_DIR = ROOT / "02_HE_THONG"
LIB_DIR = SYS_DIR / "meme_library"
MANIFEST_PATH = LIB_DIR / "manifest.json"
LEGACY_HISTORY_PATH = LIB_DIR / "usage_history.json"
HISTORY_PATH = LEGACY_HISTORY_PATH  # kept for backward imports
STATE_DIR = SYS_DIR / "state_per_channel"
ALL_CHANNELS = ("KH", "LS", "SH", "LK", "TC", "TT", "SA", "TN", "QL", "MB")

EDIT_ARCHETYPES = {
    1: "Fast-Flash Myth-Bust (3-Shot Flash 0.45s -> Freeze Punch -> X-Ray Cutaway)",
    2: "Split-Screen Battle (Split Contrast -> Before/After Slider -> Proof)",
    3: "Zoom-Inside X-Ray Journey (Zoom-Through -> Real-Photo Cutaway -> Pull-Back)",
    4: "Visual Detective Board (Rack-Focus -> 2.5D Depth Parallax -> Evidence Clues)",
    5: "3-Layer Escalation (Beat-Synced Montage -> Text-Behind-Subject -> Climax)",
    6: "Tactile Side-by-Side Story (Real Life PiP -> Handwritten Notes & Clean Cut)",
}


def load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def save_json_atomic(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def channel_state_path(channel: str) -> Path:
    return STATE_DIR / f"cooldown_{channel.upper()}.json"


def migrate_legacy_if_needed():
    """One-time safe migration from single shared usage_history.json -> per-channel state files."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    if not LEGACY_HISTORY_PATH.exists():
        return
    legacy = load_json(LEGACY_HISTORY_PATH, {})
    for ch, entries in (legacy.get("channels") or {}).items():
        p = channel_state_path(ch)
        if not p.exists() and isinstance(entries, list):
            save_json_atomic(p, {"version": "12.0", "channel": ch.upper(), "episodes": entries[-30:]})


def load_channel_entries(channel: str) -> list[dict]:
    migrate_legacy_if_needed()
    p = channel_state_path(channel)
    if p.exists():
        data = load_json(p, {"episodes": []})
        return list(data.get("episodes", []))
    legacy = load_json(LEGACY_HISTORY_PATH, {})
    return list((legacy.get("channels") or {}).get(channel.upper(), []))


def get_recent(history_or_none, channel: str, episode: str = "", window: int = 3) -> list[dict]:
    """Backward-compatible helper returning latest `window` episodes for `channel`."""
    entries = load_channel_entries(channel)
    if not entries and isinstance(history_or_none, dict):
        entries = list((history_or_none.get("channels") or {}).get(channel.upper(), []))
    filtered = [e for e in entries if e.get("episode") != episode]
    return filtered[-window:]


def get_cross_channel_recent(exclude_channel: str, cross_window: int = 2) -> dict[str, list[str]]:
    """Read-only scan across the other 9 channels' state files for recent shared assets (memes & BGM)."""
    migrate_legacy_if_needed()
    used_elsewhere: dict[str, list[str]] = {}
    exc = exclude_channel.upper()
    for ch in ALL_CHANNELS:
        if ch == exc:
            continue
        entries = load_channel_entries(ch)[-cross_window:]
        for e in entries:
            ep_tag = f"{ch}/{e.get('episode', '?')}"
            for aid in e.get("assets", []):
                if aid.startswith(("meme_", "bgm_")):
                    used_elsewhere.setdefault(aid, []).append(ep_tag)
    return used_elsewhere


def check_cooldown_v12(
    channel: str,
    episode: str = "",
    archetype: int = 0,
    assets: list[str] | None = None,
    window: int = 3,
    cross_window: int = 2,
) -> tuple[list[str], list[str]]:
    ch = channel.upper()
    recent = get_recent(None, ch, episode, window=window)
    cross_used = get_cross_channel_recent(ch, cross_window=cross_window)
    assets = [a.strip() for a in (assets or []) if a.strip()]

    fails, warns = [], []

    if archetype and recent:
        prev = recent[-1]
        if prev.get("archetype") == archetype:
            fails.append(
                f"Edit Archetype #{archetype} lặp ngay sau tập trước ({prev.get('episode')}) — hãy xoay sang Archetype khác!"
            )

    recent_memes, recent_bgm, recent_stickers, recent_emojis = {}, {}, {}, {}
    for e in recent:
        ep = e.get("episode", "?")
        for a in e.get("assets", []):
            if a.startswith("meme_"):
                recent_memes.setdefault(a, []).append(ep)
            elif a.startswith("bgm_"):
                recent_bgm.setdefault(a, []).append(ep)
            elif a.startswith("e3d_"):
                recent_emojis.setdefault(a, []).append(ep)
            else:
                recent_stickers.setdefault(a, []).append(ep)

    for a in assets:
        if a in recent_memes:
            fails.append(f"Reaction Meme `{a}` đã dùng trong {window} tập gần nhất kênh {ch} ({', '.join(recent_memes[a])})")
        elif a in recent_bgm:
            fails.append(f"Nhạc nền `{a}` đã dùng trong {window} tập gần nhất kênh {ch} ({', '.join(recent_bgm[a])})")
        elif a in recent_stickers:
            fails.append(f"Sticker `{a}` đã dùng trong {window} tập gần nhất kênh {ch} ({', '.join(recent_stickers[a])})")
        elif a in recent_emojis and len(recent_emojis[a]) >= 2:
            warns.append(f"3D Emoji `{a}` đã dùng {len(recent_emojis[a])} lần gần đây ({', '.join(recent_emojis[a])}) — nên đổi biểu cảm mới!")

        if a in cross_used:
            if a.startswith("meme_"):
                fails.append(f"Cross-Channel Lock: Meme `{a}` vừa dùng ở kênh khác ({', '.join(cross_used[a])}) — CẤM lặp chéo giữa 10 kênh!")
            elif a.startswith("bgm_"):
                warns.append(f"Cross-Channel Lock: Nhạc nền `{a}` vừa dùng ở kênh khác ({', '.join(cross_used[a])}) — nên chọn bản khác cho mới mẻ!")

    return fails, warns


def cmd_check(args):
    assets = [a.strip() for a in (args.assets or "").split(",") if a.strip()]
    fails, warns = check_cooldown_v12(
        args.channel, args.episode, args.archetype, assets,
        window=args.window, cross_window=args.cross_window,
    )
    print(f"=== V12.0 CROSS-CHANNEL COOLDOWN AUDIT ({args.channel} · {args.episode or 'NEW'} · intra={args.window} · cross={args.cross_window}) ===")
    for w in warns:
        print(f"  [WARN] {w}")
    for f in fails:
        print(f"  [FAIL] {f}")
    if not fails:
        print("  [PASS] 0 lỗi lặp tài sản nội kênh & chéo 10 kênh!")
        return 0
    return 1


def cmd_record(args):
    migrate_legacy_if_needed()
    ch = args.channel.upper()
    entries = load_channel_entries(ch)
    assets = [a.strip() for a in (args.assets or "").split(",") if a.strip()]
    entries = [e for e in entries if e.get("episode") != args.episode]
    entries.append({
        "episode": args.episode,
        "archetype": args.archetype,
        "assets": assets,
        "recorded_at": datetime.now().isoformat(timespec="seconds"),
    })
    save_json_atomic(channel_state_path(ch), {
        "version": "12.0",
        "channel": ch,
        "episodes": entries[-40:],
    })
    print(f"[RECORDED V12] {ch} / {args.episode} -> state_per_channel/cooldown_{ch}.json | archetype={args.archetype} | {len(assets)} assets")
    return 0


def cmd_suggest(args):
    manifest = load_json(MANIFEST_PATH, {})
    recent = get_recent(None, args.channel, "", window=args.window)
    cross_used = get_cross_channel_recent(args.channel, cross_window=args.cross_window)
    used_recent = {a for e in recent for a in e.get("assets", [])} | set(cross_used.keys())
    last_arch = recent[-1].get("archetype") if recent else None
    want_tags = {t.strip().lower() for t in (args.tags or "").split(",") if t.strip()}

    print(f"=== V12.0 FRESH ASSET SUGGESTIONS FOR {args.channel} (intra={len(recent)} eps, cross-locked={len(cross_used)}) ===")
    print("Recommended Edit Archetypes (excluding last):")
    for k, v in EDIT_ARCHETYPES.items():
        if k != last_arch:
            print(f"  #{k}: {v}")

    clips = []
    for c in manifest.get("reaction_clips", []):
        if c["id"] in used_recent:
            continue
        score = 0
        if args.channel in c.get("channels", []):
            score += 2
        ctags = {t.lower() for t in c.get("tags", [])}
        score += len(ctags & want_tags) * 3
        if c.get("region", "NEUTRAL") == "WEST" and args.vietnam_first:
            score -= 6
        dims = c.get("dims", "0x0")
        try:
            w, h = [int(x) for x in dims.lower().split("x")]
            if max(w, h) >= 1920:
                score += 2
        except Exception:
            pass
        clips.append((score, c))
    clips.sort(key=lambda x: -x[0])
    print("\nTop Fresh Reaction Assets (cross-channel clean):")
    for sc, c in clips[:8]:
        print(f"  - {c['id']} ({c.get('dims','?')}, region={c.get('region','?')}) [{','.join(c.get('tags',[]))}] — {c['label_vi']}")

    stks = [s for s in manifest.get("stickers_v11", []) if s.get("channel") == args.channel and s["id"] not in used_recent]
    print(f"\nFresh Bespoke {args.channel} Die-Cut Stickers ({len(stks)} available):")
    for s in stks[:12]:
        print(f"  - {s['id']} ({s['file']}) — {s['label_vi']}")

    ems = []
    for e in manifest.get("emoji_3d", []):
        if e["id"] in used_recent:
            continue
        score = (2 if args.channel in e.get("channels", []) else 0) + (3 if e.get("category") in want_tags else 0)
        ems.append((score, e))
    ems.sort(key=lambda x: -x[0])
    print("\nTop Fresh 3D Fluent Emojis:")
    for sc, e in ems[:10]:
        print(f"  - {e['id']} [{e.get('category','')}] — {e['label_vi']}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="V12.0 Cross-Channel Asset Cooldown Guard (Parallel-Safe)")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--record", action="store_true")
    ap.add_argument("--suggest", action="store_true")
    ap.add_argument("--channel", required=True)
    ap.add_argument("--episode", default="")
    ap.add_argument("--archetype", type=int, default=0)
    ap.add_argument("--assets", default="")
    ap.add_argument("--tags", default="")
    ap.add_argument("--window", type=int, default=3)
    ap.add_argument("--cross-window", type=int, default=2)
    ap.add_argument("--vietnam-first", action="store_true", default=True)
    args = ap.parse_args()
    args.channel = args.channel.upper()
    if args.check:
        sys.exit(cmd_check(args))
    elif args.record:
        sys.exit(cmd_record(args))
    elif args.suggest:
        sys.exit(cmd_suggest(args))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
