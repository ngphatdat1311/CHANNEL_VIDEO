#!/usr/bin/env python3
"""
sync_to_app.py — Automatic 1-Way Mirror from LO_TRINH_PHAT_TRIEN -> StartUpTech App
(/home/nguyendat/projects/find_product_china-ytb9/data/youtube-roadmap).

Owner Directive (2026-12-17): Whenever any YouTube episode, roadmap, schedule, channel link,
or V12/V3 playbook changes, automatically sync into the owner's app WITHOUT asking again.
Wired directly into `sync_all.py` so every episode completion & roadmap sync updates the app.

What it syncs safely (read-only on app code, writes ONLY inside `data/youtube-roadmap/`):
  1. Updates real DONE counts & channel URLs in `00_DANH_SACH_KENH_YOUTUBE_VI_EN.md`
     (preserving exact Markdown table format parsed by app's `server/agent/systemSnapshot.js`).
  2. Mirrors root docs, `config/`, `roadmap_json/` (10x500), `rules/` (incl. V12 + V3),
     and `channels/<CODE>_<NAME>/` (incl. LICH_NOI_DUNG.json, ACTIVE_LESSONS.md,
     content_playbook_v3.md, yt_crawl_report.md, channel_links.json).
  3. Builds `data/youtube-roadmap/content_calendar_sync.json` matching the app's exact
     `cjFinder.contentCalendarItems` schema (+ `sync_manifest.json`).
  4. Optional / best-effort `--push-db`: if the app's PostgreSQL DB is reachable, safely
     upserts only `roadmap-*` items into `cjFinder.contentCalendarItems` without touching
     any user-created manual items!
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_DIR = ROOT / "02_HE_THONG"
TOKENS_PATH = SYS_DIR / "config" / "design_tokens.json"

DEFAULT_APP_DIR = Path("/home/nguyendat/projects/find_product_china-ytb9")
IDX = {
    "KH": "01", "LS": "02", "SH": "03", "LK": "04", "TC": "05",
    "TT": "06", "SA": "07", "TN": "08", "QL": "09", "MB": "10",
}

ROOT_FILES = [
    "00_DANH_SACH_KENH_YOUTUBE_VI_EN.md",
    "00_HUONG_DAN_THU_MUC.txt",
    "00_KE_HOACH_AFFILIATE_MB_LK_SA.md",
    "00_LO_TRINH_2_TUAN_10_KENH.md",
    "AI_HANDOVER.md",
]

CONFIG_FILES = [
    "design_tokens.json",
    "pronunciation_dict.json",
    "v9_channel_identities.json",
    "audio_mix_matrix_v12.json",
]

RULE_FILES = [
    "V12_MASTER_CONSTITUTION.md",
    "V3_CONTENT_RETENTION_PLAYBOOK.md",
    "OWNER_RULES.md",
    "AFFILIATE_HANDBOOK.md",
    "MASTER_STANDARD.md",
    "READ_ME_FIRST.md",
    "CLAUDE_PROMPT_KIT.md",
    "ANTIGRAVITY_MANUAL.md",
]

CHANNEL_ROOT_FILES = [
    "NHAT_KY_KENH.md",
    "HO_SO_NHAN_DIEN.md",
    "MO_TA_KENH_VI.txt",
    "MO_TA_KENH_EN.txt",
    "TU_KHOA_KENH_VI_EN.txt",
    "NGUON_RIENG_KENH.md",
    "LICH_NOI_DUNG.json",
    "BAI_HOC_KENH.md",
]


def norm_title(s: str) -> str:
    return re.sub(r"[^a-z0-9à-ỹ]+", " ", (s or "").lower()).strip()


def load_channel_stats(tokens: dict) -> dict:
    """Compute active 2-week sprint + historical DONE counts + links + episodes."""
    stats = {}
    for code, info in tokens["channels"].items():
        rm_hist_path = SYS_DIR / "roadmap" / f"{IDX[code]}_{code}_500.json"
        hist_eps = json.loads(rm_hist_path.read_text(encoding="utf-8")).get("episodes", []) if rm_hist_path.exists() else []
        rm_2w_path = SYS_DIR / "roadmap_2tuan" / f"{IDX[code]}_{code}_2TUAN.json"
        sprint_eps = json.loads(rm_2w_path.read_text(encoding="utf-8")).get("episodes", []) if rm_2w_path.exists() else []

        done_s = sum(1 for e in hist_eps if str(e.get("status", "")).startswith("DONE") and e.get("format") == "SHORT")
        done_l = sum(1 for e in hist_eps if str(e.get("status", "")).startswith("DONE") and e.get("format") == "LONG")
        sprint_done = sum(1 for e in sprint_eps if str(e.get("status", "")).startswith("DONE"))
        ch_dir = ROOT / info["dir"]
        links_p = ch_dir / "CONFIG" / "channel_links.json"
        my_url = ""
        if links_p.exists():
            try:
                my_url = (json.loads(links_p.read_text(encoding="utf-8")).get("my_channel_url") or "").strip()
            except Exception:
                pass
        stats[code] = {
            "code": code,
            "idx": IDX[code],
            "name_vi": info["name_vi"],
            "name_en": info["name_en"],
            "track": info.get("monetization_track", "YPP"),
            "dir": ch_dir,
            "dir_name": ch_dir.name,
            "total": len(sprint_eps) if sprint_eps else len(hist_eps),
            "sprint_total": len(sprint_eps),
            "sprint_done": sprint_done,
            "done_total": done_s + done_l + sprint_done,
            "done_shorts": done_s + sum(1 for e in sprint_eps if str(e.get("status", "")).startswith("DONE") and e.get("format") == "SHORT"),
            "done_longs": done_l + sum(1 for e in sprint_eps if str(e.get("status", "")).startswith("DONE") and e.get("format") == "LONG"),
            "my_url": my_url,
            "episodes": hist_eps,
            "sprint_episodes": sprint_eps,
        }
    return stats


def update_channel_list_md(stats: dict) -> Path:
    """
    Update real progress numbers & channel links inside `00_DANH_SACH_KENH_YOUTUBE_VI_EN.md`,
    strictly preserving the 7-column Markdown table parsed by `server/agent/systemSnapshot.js`.
    """
    p = ROOT / "00_DANH_SACH_KENH_YOUTUBE_VI_EN.md"
    if not p.exists():
        return p
    today = datetime.now().strftime("%d/%m/%Y")
    lines = p.read_text(encoding="utf-8").splitlines()
    new_lines = []
    for ln in lines:
        if ln.startswith("# DANH SÁCH LINK 10 KÊNH YOUTUBE"):
            new_lines.append("# DANH SÁCH LINK 10 KÊNH YOUTUBE SONG NGỮ (VI & EN) — HỆ THỐNG V12.0 (10/10 ACTIVE)")
            continue
        if ln.startswith("## 1. BẢNG QUẢN LÝ TOÀN BỘ 10 KÊNH"):
            new_lines.append(f"## 1. BẢNG QUẢN LÝ TOÀN BỘ 10 KÊNH ĐỒNG LOẠT ACTIVE (CHUẨN V12.0 · {today})")
            continue
        if ln.startswith("| STT | Mã |"):
            new_lines.append("| STT | Mã | Tên kênh chính thức (VI / EN) | Link Kênh Việt Nam (VI) | Link Kênh Quốc Tế (EN) | Tiến độ V12.0 (`Sprint 2 tuần: 8 tập/kênh`) | File CSV Analytics (`00_ANALYTICS_YOUTUBE/`) |")
            continue

        cells = [c.strip() for c in ln.split("|")]
        if len(cells) >= 8 and re.fullmatch(r"\d+", cells[1]):
            code = cells[2].replace("*", "").replace("`", "").strip()
            if code in stats:
                st = stats[code]
                vi_cell = st["my_url"] if st["my_url"] else cells[4]
                en_cell = cells[5]
                sp_str = f"Sprint `{st['sprint_done']}/{st['sprint_total']}`"
                if st["done_total"] > 0:
                    parts = []
                    if st["done_shorts"]:
                        parts.append(f"{st['done_shorts']}S")
                    if st["done_longs"]:
                        parts.append(f"{st['done_longs']}L")
                    prog = f"{sp_str} · Lịch sử `{st['done_total']}` (`{' + '.join(parts)}`)"
                else:
                    prog = f"{sp_str} ({'AFF · Xây kênh' if st['track'] == 'AFF' else 'Sẵn sàng V12.0'})"
                new_lines.append(
                    f"| {st['idx']} | **{code}** | **{st['name_vi']}** / *{st['name_en']}* | {vi_cell} | {en_cell} | {prog} | `{code}_VI.csv` / `{code}_EN.csv` |"
                )
                continue
        new_lines.append(ln)

    p.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    return p


def build_content_calendar_items(stats: dict) -> list[dict]:
    """
    Build clean `cjFinder.contentCalendarItems`-compatible items from all 10 channels:
      - Recently completed / DONE episodes (matched against real YouTube crawl URLs if available -> 'published', else 'editing')
      - Top 5 upcoming priority episodes per channel (v9_sprint first, then next TODO -> 'idea' with staggered plannedDate)
    """
    items = []
    today = datetime.now().date()

    for ch_idx, code in enumerate(["KH", "LS", "SH", "LK", "TC", "TT", "SA", "TN", "QL", "MB"]):
        st = stats[code]
        ch_dir = st["dir"]

        # Load real crawled YouTube URLs to detect already-published episodes
        live_urls = {}
        crawl_p = ch_dir / "HOC_TAP" / "yt_crawl_data.json"
        if crawl_p.exists():
            try:
                cd = json.loads(crawl_p.read_text(encoding="utf-8"))
                for v in cd.get("own_videos", []):
                    live_urls[norm_title(v.get("title", ""))] = (v.get("url", ""), v.get("upload_date", ""))
            except Exception:
                pass

        eps = st["episodes"]
        done_eps = [e for e in eps if str(e.get("status", "")).startswith("DONE")]
        todo_eps = [e for e in eps if not str(e.get("status", "")).startswith("DONE")]
        # Prioritize v9_sprint episodes first
        todo_eps.sort(key=lambda e: (0 if e.get("v9_sprint") else 1, int(e.get("ep", 9999))))

        # Keep latest 15 DONE episodes per channel (avoid bloating UI with 200+ historical rows while showing all active work)
        for e in done_eps[-15:]:
            ep_code = e.get("code") or f"{code}_{e.get('ep')}"
            title_vi = e.get("title_vi") or ep_code
            fmt = e.get("format", "SHORT")
            nt = norm_title(title_vi)
            yt_url = ""
            pdate = ""
            for lt, (u, ud) in live_urls.items():
                if lt and nt and (lt[:28] in nt or nt[:28] in lt):
                    yt_url = u
                    if len(ud) == 8 and ud.isdigit():
                        pdate = f"{ud[:4]}-{ud[4:6]}-{ud[6:8]}"
                    break
            stage = "published" if yt_url else "editing"
            items.append({
                "id": f"roadmap-{ep_code}",
                "title": f"[{code} · {fmt}] {title_vi}",
                "stage": stage,
                "plannedDate": pdate,
                "publishedLinks": {"youtube": yt_url, "facebook": "", "tiktok": ""},
                "notes": f"Mã tập: {ep_code} | Trạng thái gốc: {e.get('status')} | Trụ cột: {e.get('pillar', '')} | Kênh: {st['name_vi']}",
                "description": e.get("hook_3s", ""),
                "sourceOwner": "",
                "sourceUrl": "",
                "rightsStatus": "not_requested",
                "rightsEvidenceUrl": "",
                "rightsExpiryDate": "",
            })

        # Active 2-Week Sprint episodes (all 8 episodes/channel mapped to Mon/Wed/Fri Short + Sat Long over 2 weeks)
        sprint_eps = st.get("sprint_episodes") or []
        if sprint_eps:
            sprint_dates = [
                "2026-12-21", "2026-12-23", "2026-12-25", "2026-12-26",
                "2026-12-28", "2026-12-30", "2027-01-01", "2027-01-02",
            ]
            for k, e in enumerate(sprint_eps):
                ep_code = e.get("code") or f"{code}_{k+1}"
                title_vi = e.get("title_vi") or ep_code
                fmt = e.get("format", "SHORT")
                plan_d = e.get("planned_date") or (sprint_dates[k] if k < len(sprint_dates) else (today + timedelta(days=k * 2)).isoformat())
                is_ep_done = str(e.get("status", "")).startswith("DONE")
                items.append({
                    "id": f"roadmap-{ep_code}",
                    "title": f"[{code} · {fmt}] {title_vi}",
                    "stage": "editing" if is_ep_done else "idea",
                    "plannedDate": plan_d,
                    "publishedLinks": {"youtube": "", "facebook": "", "tiktok": ""},
                    "notes": f"Sprint 2 tuần (Tuần {e.get('week', '')}) | Mã tập: {ep_code} | Xu hướng: {e.get('trend_context', '')} | Kênh: {st['name_vi']}",
                    "description": e.get("hook_3s", ""),
                    "sourceOwner": "",
                    "sourceUrl": "",
                    "rightsStatus": "not_requested",
                    "rightsEvidenceUrl": "",
                    "rightsExpiryDate": "",
                })
        else:
            for k, e in enumerate(todo_eps[:5]):
                ep_code = e.get("code") or f"{code}_{e.get('ep')}"
                title_vi = e.get("title_vi") or ep_code
                fmt = e.get("format", "SHORT")
                plan_d = (today + timedelta(days=k * 2 + (ch_idx % 3))).isoformat()
                items.append({
                    "id": f"roadmap-{ep_code}",
                    "title": f"[{code} · {fmt}] {title_vi}",
                    "stage": "idea",
                    "plannedDate": plan_d,
                    "publishedLinks": {"youtube": "", "facebook": "", "tiktok": ""},
                    "notes": f"Mã tập: {ep_code} | Lộ trình V12/V3 | Trụ cột: {e.get('pillar', '')} | Kênh: {st['name_vi']}",
                    "description": e.get("hook_3s", ""),
                    "sourceOwner": "",
                    "sourceUrl": "",
                    "rightsStatus": "not_requested",
                    "rightsEvidenceUrl": "",
                    "rightsExpiryDate": "",
                })

    return items


def push_to_app_postgres(app_dir: Path, cal_items: list[dict], stats: dict) -> tuple[bool, str]:
    """
    Best-effort safe upsert into app's PostgreSQL KV (`cjFinder.contentCalendarItems`):
    Only inserts/updates items with `id.startsWith('roadmap-')`; NEVER touches user-created items!
    """
    env_p = app_dir / ".env"
    if not env_p.exists():
        return False, "no .env in app_dir"

    cal_json = json.dumps(cal_items, ensure_ascii=False)
    node_code = r"""
const fs = require("fs");
const path = require("path");
const appDir = process.argv[1];
for (const line of fs.readFileSync(path.join(appDir, ".env"), "utf8").split("\n")) {
  const m = line.match(/^([A-Z0-9_]+)=(.*)$/);
  if (m && !process.env[m[1]]) process.env[m[1]] = m[2].trim().replace(/^["']|["']$/g, "");
}
const incoming = JSON.parse(fs.readFileSync(0, "utf8"));
const db = require(path.join(appDir, "server/db"));
(async () => {
  try {
    const existing = await db.getData("cjFinder.contentCalendarItems");
    const cur = Array.isArray(existing) ? existing : [];
    const manual = cur.filter(x => !String(x?.id || "").startsWith("roadmap-"));
    const existingRoad = new Map(cur.filter(x => String(x?.id || "").startsWith("roadmap-")).map(x => [x.id, x]));
    const mergedRoad = incoming.map(it => {
      const old = existingRoad.get(it.id);
      if (!old) return it;
      // Preserve user's manual stage/publishedLinks/plannedDate if user already edited it in app
      return {
        ...it,
        stage: old.stage === "published" ? "published" : it.stage,
        plannedDate: old.plannedDate || it.plannedDate,
        publishedLinks: {
          youtube: old.publishedLinks?.youtube || it.publishedLinks.youtube,
          facebook: old.publishedLinks?.facebook || "",
          tiktok: old.publishedLinks?.tiktok || "",
        },
      };
    });
    const finalArr = [...manual, ...mergedRoad];
    await db.setData("cjFinder.contentCalendarItems", finalArr);
    console.log(`DB_SYNC_OK manual=${manual.length} roadmap=${mergedRoad.length} total=${finalArr.length}`);
    process.exit(0);
  } catch (e) {
    console.error("DB_OFFLINE:", e.message);
    process.exit(2);
  }
})();
"""
    try:
        r = subprocess.run(["node", "-e", node_code, str(app_dir)], input=cal_json, text=True, capture_output=True, timeout=15)
    except (subprocess.TimeoutExpired, OSError) as exc:
        return False, f"DB sync timeout/error: {exc}"
    if r.returncode == 0:
        return True, r.stdout.strip()
    return False, (r.stderr.strip() or r.stdout.strip() or "DB unreachable")


def sync_to_app(app_dir: Path, push_db: bool = True) -> dict:
    if not app_dir.exists():
        print(f"[APP SYNC SKIP] App directory not found: {app_dir}")
        return {"skipped": True}

    tokens = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    stats = load_channel_stats(tokens)

    # 1. Keep 00_DANH_SACH_KENH_YOUTUBE_VI_EN.md accurate before mirroring
    update_channel_list_md(stats)

    target = app_dir / "data" / "youtube-roadmap"
    (target / "config").mkdir(parents=True, exist_ok=True)
    (target / "roadmap_2tuan").mkdir(parents=True, exist_ok=True)
    (target / "roadmap_json").mkdir(parents=True, exist_ok=True)
    (target / "rules").mkdir(parents=True, exist_ok=True)
    (target / "channels").mkdir(parents=True, exist_ok=True)

    # Remove stale 5000-video mirror file if present
    stale_root_md = target / "00_LO_TRINH_5000_VIDEO_10_KENH.md"
    if stale_root_md.exists():
        stale_root_md.unlink()

    copied = 0

    def cp(src: Path, dst: Path):
        nonlocal copied
        if src.exists() and src.is_file():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied += 1

    # 2. Root files
    for f in ROOT_FILES:
        cp(ROOT / f, target / f)

    # 3. Config files
    for f in CONFIG_FILES:
        cp(SYS_DIR / "config" / f, target / "config" / f)

    # 4. Rules
    for f in RULE_FILES:
        cp(SYS_DIR / "rules" / f, target / "rules" / f)

    # 5. Active 2-Week Sprint JSONs, historical JSONs & Channels
    for code, st in stats.items():
        rm_2w_json = SYS_DIR / "roadmap_2tuan" / f"{st['idx']}_{code}_2TUAN.json"
        cp(rm_2w_json, target / "roadmap_2tuan" / rm_2w_json.name)

        rm_json = SYS_DIR / "roadmap" / f"{st['idx']}_{code}_500.json"
        cp(rm_json, target / "roadmap_json" / rm_json.name)

        ch_dst = target / "channels" / st["dir_name"]
        ch_dst.mkdir(parents=True, exist_ok=True)
        stale_ch_md = ch_dst / f"{code}_LO_TRINH_500.md"
        if stale_ch_md.exists():
            stale_ch_md.unlink()

        ch_src = st["dir"]
        cp(ch_src / f"{code}_LO_TRINH_2_TUAN.md", ch_dst / f"{code}_LO_TRINH_2_TUAN.md")
        for cf in CHANNEL_ROOT_FILES:
            cp(ch_src / cf, ch_dst / cf)
        # V12/V3 Channel Pod files (learning, crawler report, content playbook, links, profile)
        cp(ch_src / "HOC_TAP" / "ACTIVE_LESSONS.md", ch_dst / "ACTIVE_LESSONS.md")
        cp(ch_src / "HOC_TAP" / "yt_crawl_report.md", ch_dst / "yt_crawl_report.md")
        cp(ch_src / "CONFIG" / "content_playbook_v3.md", ch_dst / "content_playbook_v3.md")
        cp(ch_src / "CONFIG" / "channel_links.json", ch_dst / "channel_links.json")
        cp(ch_src / "CONFIG" / "channel_profile.json", ch_dst / "channel_profile.json")

    # 6. Build unified Content Calendar JSON (exact app schema) + Sync Manifest
    cal_items = build_content_calendar_items(stats)
    (target / "content_calendar_sync.json").write_text(
        json.dumps(cal_items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    copied += 1

    total_done = sum(s["done_total"] for s in stats.values())
    total_sprint = sum(s["sprint_total"] for s in stats.values())
    total_sprint_done = sum(s["sprint_done"] for s in stats.values())
    manifest = {
        "synced_at": datetime.now().isoformat(timespec="seconds"),
        "source_root": str(ROOT),
        "version": "V12.0 + V3 (2-Week Rolling Sprint)",
        "sprint_window": "20/12/2026 – 02/01/2027",
        "total_channels": len(stats),
        "sprint_videos_planned": total_sprint,
        "sprint_videos_done": total_sprint_done,
        "total_videos_done_historical": total_done,
        "calendar_items_generated": len(cal_items),
        "channels": {
            c: {
                "name_vi": s["name_vi"],
                "track": s["track"],
                "sprint_done": s["sprint_done"],
                "sprint_total": s["sprint_total"],
                "done": s["done_total"],
                "done_shorts": s["done_shorts"],
                "done_longs": s["done_longs"],
                "my_channel_url": s["my_url"],
            }
            for c, s in stats.items()
        },
    }
    (target / "sync_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    copied += 1

    db_status = "skipped"
    if push_db:
        ok_db, msg_db = push_to_app_postgres(app_dir, cal_items, stats)
        db_status = msg_db
        if ok_db:
            print(f"[APP DB SYNC OK] {msg_db}")
        else:
            print(f"[APP DB OFFLINE] {msg_db} (files + content_calendar_sync.json synced cleanly; run again when Postgres is up)")

    print(
        f"[APP SYNC V12/V3 OK] {copied} files mirrored -> {target} | "
        f"Sprint 2 tuần={total_sprint_done}/{total_sprint} (Lịch sử={total_done}) | Calendar items={len(cal_items)}"
    )
    return {"copied": copied, "total_done": total_done, "calendar_items": len(cal_items), "db_status": db_status}


def main():
    ap = argparse.ArgumentParser(description="Sync LO_TRINH_PHAT_TRIEN YouTube data -> StartUpTech App")
    ap.add_argument("--app-dir", default=str(DEFAULT_APP_DIR), help="Target app repo directory")
    ap.add_argument("--no-db", action="store_true", help="Skip PostgreSQL calendar upsert check")
    args = ap.parse_args()
    sync_to_app(Path(args.app_dir), push_db=not args.no_db)


if __name__ == "__main__":
    main()
