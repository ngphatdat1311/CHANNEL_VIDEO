#!/usr/bin/env python3
"""
yt_channel_crawler.py — V12/V3 Zero-Cost YouTube Channel & Competitor Crawler (Powered by yt-dlp)

Reads `01_KENH/<CODE>_<NAME>/CONFIG/channel_links.json` (and optional YouTube Studio CSVs in
`HOC_TAP/ANALYTICS_CSV/` or `00_ANALYTICS_YOUTUBE/`), crawls:
  1. Owner's own channel (`/shorts` + `/videos`): views, views/day, likes, like-rate, comments count,
     duration, upload date, and real audience comments!
  2. Competitor channels: detects high-outlier videos (`views / channel_median >= 1.8x`) to learn
     winning hooks, titles, lengths, and topics.
  3. Optional YouTube Studio CSV analytics (CTR %, Impressions, Average % Viewed, Subscribers).

Outputs directly into `01_KENH/<CODE>_<NAME>/HOC_TAP/`:
  - `yt_crawl_data.json`   (structured dataset for `self_learning_engine.py` in V3 Đợt 3)
  - `yt_crawl_report.md`   (concise Vietnamese diagnostic report & recommendations for next episode)

Usage:
  python3 02_HE_THONG/tools/yt_channel_crawler.py --channel KH
  python3 02_HE_THONG/tools/yt_channel_crawler.py --channel SH --max-own 20 --max-comp 10
  python3 02_HE_THONG/tools/yt_channel_crawler.py --channel ALL
"""
import argparse
import csv
import json
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_DIR = ROOT / "02_HE_THONG"
TOKENS_PATH = SYS_DIR / "config" / "design_tokens.json"
LEGACY_ANALYTICS_DIR = ROOT / "00_ANALYTICS_YOUTUBE"


def resolve_channel_dir(code: str) -> Path:
    tokens = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    return ROOT / tokens["channels"][code.upper()]["dir"]


def normalize_channel_base(url: str) -> str:
    u = (url or "").strip().rstrip("/")
    for suf in ("/videos", "/shorts", "/streams", "/featured", "/playlists"):
        if u.lower().endswith(suf):
            u = u[: -len(suf)]
    return u


def list_tab_ids(channel_base: str, tab: str, limit: int) -> list[dict]:
    """Fast flat-playlist listing of a channel tab (`/shorts` or `/videos`)."""
    url = f"{channel_base}/{tab}"
    cmd = [
        "yt-dlp", "--flat-playlist", "--playlist-end", str(limit),
        "--extractor-args", "youtube:lang=vi",
        "--dump-json", "--no-warnings", url,
    ]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=40)
    except (subprocess.TimeoutExpired, OSError) as exc:
        print(f"  [CRAWL WARN] Timeout/error listing {url}: {exc}", file=sys.stderr)
        return []
    items = []
    if p.returncode != 0 and not p.stdout.strip():
        return items
    for line in p.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        vid = d.get("id")
        if not vid:
            continue
        items.append({
            "id": vid,
            "tab": tab,
            "title": d.get("title") or "",
            "view_count": d.get("view_count"),
            "duration": d.get("duration"),
            "url": f"https://www.youtube.com/shorts/{vid}" if tab == "shorts" else f"https://www.youtube.com/watch?v={vid}",
        })
    return items


def fetch_video_detail(item: dict, with_comments: bool = True, max_comments: int = 15) -> dict:
    """Fetch full metadata (views, likes, comments count, upload_date, duration, real comments) for 1 video."""
    vid = item["id"]
    url = f"https://www.youtube.com/watch?v={vid}"
    cmd = [
        "yt-dlp", "--skip-download", "--dump-single-json", "--no-warnings",
        "--extractor-args", f"youtube:lang=vi;max_comments={max_comments},all,0",
    ]
    if with_comments:
        cmd.append("--write-comments")
    cmd.append(url)
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=40)
        if p.returncode != 0 or not p.stdout.strip():
            return item
        d = json.loads(p.stdout)
    except Exception:
        return item

    views = int(d.get("view_count") or 0)
    raw_likes = d.get("like_count")
    likes_known = raw_likes is not None
    likes = int(raw_likes or 0)
    ccount = int(d.get("comment_count") or 0)
    dur = float(d.get("duration") or item.get("duration") or 0)
    udate = str(d.get("upload_date") or "")
    age_days = 1.0
    if len(udate) == 8 and udate.isdigit():
        try:
            dt = datetime.strptime(udate, "%Y%m%d")
            age_days = max(1.0, (datetime.now() - dt).days or 1.0)
        except Exception:
            pass

    raw_comments = d.get("comments") or []
    clean_comments = []
    for cm in raw_comments[:max_comments]:
        txt = (cm.get("text") or "").strip().replace("\n", " ")
        if txt:
            clean_comments.append({
                "author": cm.get("author") or "Viewer",
                "likes": int(cm.get("like_count") or 0),
                "text": txt[:240],
            })

    return {
        "id": vid,
        "format": "SHORT" if (item.get("tab") == "shorts" or (0 < dur <= 65)) else "LONG",
        "title": d.get("title") or item.get("title") or "",
        "url": item.get("url") or url,
        "upload_date": udate,
        "age_days": int(age_days),
        "duration_s": round(dur, 1),
        "views": views,
        "views_per_day": round(views / age_days, 1),
        "likes": likes,
        "likes_known": likes_known,
        "like_rate_pct": round((likes / views) * 100, 2) if (views > 0 and likes_known) else None,
        "comment_count": ccount,
        "comments": clean_comments,
    }


def crawl_channel_videos(channel_url: str, max_per_tab: int = 12, with_comments: bool = True, workers: int = 4) -> list[dict]:
    base = normalize_channel_base(channel_url)
    if not base or not base.startswith("http"):
        return []
    listed = []
    seen = set()
    for tab in ("shorts", "videos"):
        for it in list_tab_ids(base, tab, limit=max_per_tab):
            if it["id"] not in seen:
                seen.add(it["id"])
                listed.append(it)
    if not listed:
        return []

    results = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(fetch_video_detail, it, with_comments) for it in listed]
        for f in as_completed(futs):
            r = f.result()
            if r and "views" in r:
                results.append(r)
    results.sort(key=lambda x: x.get("views", 0), reverse=True)
    return results


def load_studio_csvs(channel_code: str, ch_dir: Path) -> list[dict]:
    """Read optional YouTube Studio exported CSVs (VI or EN headers) for CTR / Retention / Impressions."""
    ch = channel_code.upper()
    candidates = list((ch_dir / "HOC_TAP" / "ANALYTICS_CSV").glob("*.csv"))
    if LEGACY_ANALYTICS_DIR.exists():
        for p in LEGACY_ANALYTICS_DIR.glob(f"{ch}*.csv"):
            candidates.append(p)
    rows = []
    for p in candidates:
        try:
            with p.open("r", encoding="utf-8-sig", newline="") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    title = r.get("Video title") or r.get("Tiêu đề video") or r.get("Nội dung") or ""
                    if not title or title.lower() in ("total", "tổng"):
                        continue
                    rows.append({
                        "source_csv": p.name,
                        "title": title.strip(),
                        "views": r.get("Views") or r.get("Lượt xem") or "",
                        "impressions": r.get("Impressions") or r.get("Số lượt hiển thị") or "",
                        "ctr_pct": r.get("Impressions click-through rate (%)") or r.get("Tỷ lệ nhấp của số lượt hiển thị (%)") or "",
                        "avg_pct_viewed": r.get("Average percentage viewed (%)") or r.get("Phần trăm đã xem trung bình (%)") or "",
                        "subs": r.get("Subscribers") or r.get("Người đăng ký") or "",
                    })
        except Exception:
            continue
    return rows


def fmt_like(v: dict) -> str:
    if v.get("likes_known") is False or v.get("like_rate_pct") is None:
        return "N/A"
    return f"{v['likes']} ({v['like_rate_pct']}%)"


def build_report_md(code: str, name_vi: str, my_url: str, own_vids: list[dict], comp_reports: list[dict], csv_rows: list[dict]) -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        f"# BÁO CÁO TỰ CÀO & PHÂN TÍCH KÊNH YOUTUBE — {code} ({name_vi})",
        "",
        f"> **Cập nhật:** `{now_str}` · **Link kênh:** {my_url or '*(Chưa điền trong `CONFIG/channel_links.json`)*'} · **Công cụ:** `yt_channel_crawler.py` (`yt-dlp` 0đ)",
        "",
    ]

    shorts = [v for v in own_vids if v["format"] == "SHORT"]
    longs = [v for v in own_vids if v["format"] == "LONG"]

    if own_vids:
        total_v = sum(v["views"] for v in own_vids)
        med_v = int(statistics.median([v["views"] for v in own_vids]))
        known_lr = [v["like_rate_pct"] for v in own_vids if v.get("like_rate_pct") is not None]
        avg_like_str = f"{round(sum(known_lr) / len(known_lr), 2)}%" if known_lr else "N/A"
        med_s = int(statistics.median([v["views"] for v in shorts])) if shorts else 0
        med_l = int(statistics.median([v["views"] for v in longs])) if longs else 0

        lines += [
            "## 1. Tổng quan Hiệu suất Kênh của mình",
            f"- **Đã cào:** `{len(own_vids)}` video (`{len(shorts)}` Shorts · trung vị `{med_s:,}` view | `{len(longs)}` Long · trung vị `{med_l:,}` view)",
            f"- **Tổng lượt xem:** `{total_v:,}` · **Trung vị chung:** `{med_v:,}` · **Tỷ lệ Like TB (video có số liệu):** `{avg_like_str}`",
            "",
            "### Top video thắng nhất (Theo lượt xem & tốc độ view/ngày)",
            "| Định dạng | Lượt xem | View/ngày | Like (%) | Bình luận | Thời lượng | Tiêu đề |",
            "|---|---:|---:|---:|---:|---:|---|",
        ]
        for v in own_vids[:6]:
            lines.append(
                f"| {v['format']} | `{v['views']:,}` | **{v['views_per_day']}** | {fmt_like(v)} | {v['comment_count']} | {v['duration_s']}s | [{v['title'][:58]}]({v['url']}) |"
            )

        by_vel = sorted(own_vids, key=lambda x: x.get("views_per_day", 0), reverse=True)[:3]
        if by_vel:
            lines += [
                "",
                "### Video đang tăng tốc đề xuất nhanh nhất (`View/ngày`)",
                "| Định dạng | View/ngày | Tổng view | Tuổi (ngày) | Tiêu đề |",
                "|---|---:|---:|---:|---|",
            ]
            for v in by_vel:
                lines.append(
                    f"| {v['format']} | **`{v['views_per_day']}`** | `{v['views']:,}` | {v.get('age_days', 1)} | [{v['title'][:58]}]({v['url']}) |"
                )

        if len(shorts) >= 3:
            weak_s = sorted(shorts, key=lambda x: x["views"])[:3]
            lines += [
                "",
                "### Shorts yếu view nhất (So riêng trong nhóm Shorts — mổ xẻ Hook 2,5s & Nhịp cắt)",
                "| Lượt xem | View/ngày | Like (%) | Thời lượng | Tiêu đề |",
                "|---:|---:|---:|---:|---|",
            ]
            for v in weak_s:
                lines.append(
                    f"| `{v['views']:,}` | {v['views_per_day']} | {fmt_like(v)} | {v['duration_s']}s | [{v['title'][:58]}]({v['url']}) |"
                )

        if longs:
            lines += [
                "",
                "### Video Dài (Long 16:9) — Hiệu suất & Độ hút đề xuất",
                "| Lượt xem | View/ngày | Like (%) | Thời lượng | Tiêu đề |",
                "|---:|---:|---:|---:|---|",
            ]
            for v in sorted(longs, key=lambda x: x["views"], reverse=True)[:5]:
                lines.append(
                    f"| `{v['views']:,}` | {v['views_per_day']} | {fmt_like(v)} | {v['duration_s']}s | [{v['title'][:58]}]({v['url']}) |"
                )

        # Collect real viewer comments
        all_cmts = []
        for v in own_vids:
            for cm in v.get("comments", []):
                all_cmts.append((cm["likes"], v["title"][:40], cm["author"], cm["text"]))
        all_cmts.sort(key=lambda x: -x[0])
        lines += ["", "### Phản hồi & Bình luận thật từ Khán giả"]
        if all_cmts:
            for lk, vtitle, auth, txt in all_cmts[:15]:
                lines.append(f"- **[{vtitle}…]** *{auth}* (`👍 {lk}`): \"{txt}\"")
        else:
            lines.append("- *(Chưa có bình luận công khai trên các video vừa cào — tăng cường gài câu hỏi Identity Split ở 1,5s cuối để kích thích bình luận!)*")
    else:
        lines += [
            "## 1. Hiệu suất Kênh của mình",
            "- *(Chưa cào được video: hãy điền link kênh YouTube thật vào `CONFIG/channel_links.json` trường `my_channel_url` hoặc chạy `yt_channel_crawler.py --channel " + code + " --set-url https://www.youtube.com/@...`.)*",
        ]

    lines += ["", "## 2. Phân tích Video Đột Biến (Outlier) từ Kênh Đối Thủ"]
    any_comp = False
    top_comp_outliers = []
    for cr in comp_reports:
        vids = cr.get("videos", [])
        if not vids:
            continue
        any_comp = True
        med = max(1, int(statistics.median([v["views"] for v in vids])))
        outliers = [v for v in vids if v["views"] / med >= 1.5] or vids[:3]
        lines += [
            f"### Đối thủ: {cr['name']} (Trung vị: `{med:,}` view · {cr['url']})",
            "| Hệ số đột biến | Lượt xem | Định dạng | Thời lượng | Tiêu đề đối thủ |",
            "|---:|---:|---|---:|---|",
        ]
        for v in outliers[:5]:
            ratio = round(v["views"] / med, 2)
            top_comp_outliers.append((ratio, cr["name"], v["title"], v["views"]))
            lines.append(
                f"| **`{ratio}×`** | `{v['views']:,}` | {v['format']} | {v['duration_s']}s | [{v['title'][:60]}]({v['url']}) |"
            )
    if not any_comp:
        lines.append("- *(Chưa có dữ liệu đối thủ — kiểm tra lại URL trong `CONFIG/channel_links.json`.)*")

    lines += ["", "## 3. Dữ liệu Nội bộ YouTube Studio CSV (CTR & Retention)"]
    if csv_rows:
        lines += [
            "| Tệp CSV | Tiêu đề | Lượt xem | Hiển thị | CTR (%) | % Xem TB | Sub mới |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
        for r in csv_rows[:10]:
            lines.append(
                f"| `{r['source_csv']}` | {r['title'][:45]} | {r['views']} | {r['impressions']} | {r['ctr_pct']} | {r['avg_pct_viewed']} | {r['subs']} |"
            )
    else:
        lines.append("- *(Chưa có file CSV. Khi cần phân tích sâu CTR/Retention, xuất CSV từ YouTube Studio rồi thả vào `HOC_TAP/ANALYTICS_CSV/`.)*")

    # Actionable automatic insights for next episode
    lines += ["", "## 4. Khuyến nghị Hành động Tự động cho Tập Kế Tiếp"]
    rec_n = 1
    if own_vids:
        top1 = own_vids[0]
        fastest = max(own_vids, key=lambda x: x.get("views_per_day", 0))
        if top1["views"] > 0:
            lines.append(f"{rec_n}. **Nhân bản góc đánh thắng (Tổng view):** Video *{top1['title']}* dẫn đầu (`{top1['views']:,}` view, `{top1['views_per_day']}` view/ngày) — đào sâu các chủ đề sát đời sống/Việt Nam tương tự.")
            rec_n += 1
        if fastest["id"] != top1["id"] and fastest["views_per_day"] > top1["views_per_day"]:
            lines.append(f"{rec_n}. **Đà tăng trưởng nóng nhất:** *{fastest['title']}* đang đạt **`{fastest['views_per_day']}` view/ngày** — ưu tiên làm phần nối tiếp hoặc Video Dài đào sâu ngay tuần này.")
            rec_n += 1
        if shorts:
            long_shorts = [v for v in shorts if v["duration_s"] > 61]
            if long_shorts:
                lines.append(f"{rec_n}. **Rút gọn nhịp Shorts:** Có `{len(long_shorts)}` Short dài > 60s (VD: *{long_shorts[0]['title'][:42]}…* `{long_shorts[0]['duration_s']}s`) — tập tới giữ gọn `48–58s` để bật Seamless Loop & đẩy tỷ lệ xem hết > 90%.")
                rec_n += 1
            low_s = sorted(shorts, key=lambda x: x["views"])[0]
            med_s = statistics.median([v["views"] for v in shorts])
            if low_s["views"] < max(300, med_s * 0.55):
                lines.append(f"{rec_n}. **Cứu Hook 2,5s Shorts:** Short *{low_s['title']}* chỉ đạt `{low_s['views']:,}` view (thấp hơn trung vị `{int(med_s):,}`) — mổ xẻ lại 2,5s mở đầu & mức độ tò mò của tiêu đề.")
                rec_n += 1
        if longs:
            high_like_low_v = [v for v in longs if (v.get("like_rate_pct") or 0) >= 3.0 and v["views"] < 300]
            if high_like_low_v:
                v0 = high_like_low_v[0]
                lines.append(f"{rec_n}. **Nghịch lý Long chất lượng cao nhưng ít view:** *{v0['title']}* có tỷ lệ Like cực cao (`{v0['like_rate_pct']}%`) nhưng mới `{v0['views']}` view → **nội dung rất ổn, nút thắt nằm ở Thumbnail/Tiêu đề (CTR) và thiếu cầu nối Shorts→Long (Related Video)!**")
                rec_n += 1
        if all(v["comment_count"] < 2 for v in own_vids[:5]):
            lines.append(f"{rec_n}. **Kích hoạt Bẫy Bình Luận (Identity Split):** Lượng bình luận hiện thấp — ở tập tới dùng kết kiểu *Chia 2 phe tranh luận* 1,5s cuối thay vì kết đóng.")
            rec_n += 1
    else:
        lines.append("1. Dán link kênh YouTube thật vào `CONFIG/channel_links.json` (hoặc truyền `--set-url`) và chạy lại để kích hoạt vòng lặp học từ dữ liệu thật.")
        rec_n += 1

    if top_comp_outliers:
        top_comp_outliers.sort(key=lambda x: -x[0])
        r0, cname, ctitle, cviews = top_comp_outliers[0]
        lines.append(f"{rec_n}. **Học góc đột biến từ đối thủ:** *{cname}* có video đạt **`{r0}×` trung vị** (`{cviews:,}` view): *\"{ctitle}\"* — tham khảo cấu trúc tò mò/góc phản trực giác để Việt hóa phù hợp DNA kênh `{code}`.")

    return "\n".join(lines) + "\n"


def crawl_one_channel(code: str, max_own: int = 12, max_comp: int = 6, skip_competitors: bool = False) -> dict:
    ch = code.upper()
    tokens = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    info = tokens["channels"][ch]
    ch_dir = ROOT / info["dir"]
    links_p = ch_dir / "CONFIG" / "channel_links.json"
    links = json.loads(links_p.read_text(encoding="utf-8")) if links_p.exists() else {}

    my_url = (links.get("my_channel_url") or "").strip()
    print(f"\n=== CRAWLING CHANNEL {ch} ({info['name_vi']}) ===", flush=True)
    own_vids = []
    if my_url:
        print(f"  [OWN] Crawling {my_url} (up to {max_own}/tab)...", flush=True)
        own_vids = crawl_channel_videos(my_url, max_per_tab=max_own, with_comments=True)
        print(f"  [OWN OK] {len(own_vids)} videos fetched", flush=True)
    else:
        print(f"  [OWN SKIP] my_channel_url is empty in {links_p.name}", flush=True)

    comp_reports = []
    if not skip_competitors:
        for comp in (links.get("competitor_urls") or [])[:3]:
            cu = (comp.get("url") or "").strip()
            cn = comp.get("name") or cu
            if not cu:
                continue
            print(f"  [COMP] Crawling {cn} ({cu}, up to {max_comp}/tab)...", flush=True)
            cvids = crawl_channel_videos(cu, max_per_tab=max_comp, with_comments=False)
            print(f"  [COMP OK] {cn}: {len(cvids)} videos", flush=True)
            comp_reports.append({"name": cn, "url": cu, "videos": cvids})

    csv_rows = load_studio_csvs(ch, ch_dir)
    ht_dir = ch_dir / "HOC_TAP"
    ht_dir.mkdir(parents=True, exist_ok=True)

    payload = {
        "version": "12.0-V3",
        "crawled_at": datetime.now().isoformat(timespec="seconds"),
        "channel": ch,
        "name_vi": info["name_vi"],
        "my_channel_url": my_url,
        "own_videos": own_vids,
        "competitors": comp_reports,
        "studio_csv_rows": csv_rows,
    }
    (ht_dir / "yt_crawl_data.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = build_report_md(ch, info["name_vi"], my_url, own_vids, comp_reports, csv_rows)
    (ht_dir / "yt_crawl_report.md").write_text(md, encoding="utf-8")
    print(f"[CRAWL V3 DONE] {ch} -> {ht_dir / 'yt_crawl_report.md'} & yt_crawl_data.json", flush=True)
    # Auto-feed into V3 Self-Learning Brain
    sl_tool = Path(__file__).with_name("self_learning_engine.py")
    if sl_tool.exists():
        subprocess.run([sys.executable, str(sl_tool), "--channel", ch, "--ingest-crawl"], check=False)
    return payload


def main():
    ap = argparse.ArgumentParser(description="V3 Zero-Cost YouTube Channel & Competitor Crawler (yt-dlp)")
    ap.add_argument("--channel", required=True, help="Channel code (KH, LS, SH, LK, TC, TT, SA, TN, QL, MB, or ALL)")
    ap.add_argument("--set-url", default="", help="Save/update my_channel_url in CONFIG/channel_links.json before crawling")
    ap.add_argument("--max-own", type=int, default=12, help="Max videos per tab (/shorts & /videos) on own channel")
    ap.add_argument("--max-comp", type=int, default=6, help="Max videos per tab on each competitor channel")
    ap.add_argument("--skip-competitors", action="store_true", help="Only crawl own channel (faster)")
    ap.add_argument("--rebuild-report", action="store_true", help="Rebuild yt_crawl_report.md from existing yt_crawl_data.json (offline)")
    args = ap.parse_args()

    tokens = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    if args.set_url and args.channel.upper() != "ALL":
        ch = args.channel.upper()
        ch_dir = ROOT / tokens["channels"][ch]["dir"]
        links_p = ch_dir / "CONFIG" / "channel_links.json"
        links = json.loads(links_p.read_text(encoding="utf-8")) if links_p.exists() else {"channel_code": ch}
        links["my_channel_url"] = args.set_url.strip()
        links_p.write_text(json.dumps(links, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[LINK SAVED] {ch} -> {links['my_channel_url']}")

    codes = list(tokens["channels"].keys()) if args.channel.upper() == "ALL" else [args.channel.upper()]
    if args.rebuild_report:
        for ch in codes:
            info = tokens["channels"][ch]
            ch_dir = ROOT / info["dir"]
            ht_dir = ch_dir / "HOC_TAP"
            jp = ht_dir / "yt_crawl_data.json"
            if not jp.exists():
                print(f"[SKIP] {ch}: no yt_crawl_data.json")
                continue
            d = json.loads(jp.read_text(encoding="utf-8"))
            csv_rows = load_studio_csvs(ch, ch_dir)
            d["studio_csv_rows"] = csv_rows
            md = build_report_md(ch, info["name_vi"], d.get("my_channel_url", ""), d.get("own_videos", []), d.get("competitors", []), csv_rows)
            (ht_dir / "yt_crawl_report.md").write_text(md, encoding="utf-8")
            print(f"[REBUILT REPORT] {ch} -> {ht_dir / 'yt_crawl_report.md'}")
        return

    for ch in codes:
        crawl_one_channel(ch, max_own=args.max_own, max_comp=args.max_comp, skip_competitors=args.skip_competitors)


if __name__ == "__main__":
    main()
