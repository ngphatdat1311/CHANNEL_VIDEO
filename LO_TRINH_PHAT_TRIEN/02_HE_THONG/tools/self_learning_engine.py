#!/usr/bin/env python3
"""
self_learning_engine.py — V12/V3 Self-Learning Brain for All 10 Independent YouTube Channels.

Turns passive text logs (`BAI_HOC_KENH.md`) + real YouTube performance data (`HOC_TAP/yt_crawl_data.json`)
into a structured, evolving per-channel memory (`HOC_TAP/learning_db.json`) with strict lifecycle states:
  NEW -> ACTIVE -> HARD_BLOCK (on recurring flaws) or VERIFIED_FIXED (after 3 clean episodes).

Generates compact, high-signal `HOC_TAP/ACTIVE_LESSONS.md` (<= 7 sharpest active rules + live YouTube
signals) that `sync_ai_files.py` injects directly into each channel's `GEMINI.md` / `CLAUDE.md` / `SKILL.md`.

Usage:
  python3 02_HE_THONG/tools/self_learning_engine.py --channel ALL --migrate
  python3 02_HE_THONG/tools/self_learning_engine.py --channel KH --ingest-crawl
  python3 02_HE_THONG/tools/self_learning_engine.py --channel KH --status
  python3 02_HE_THONG/tools/self_learning_engine.py --channel KH --record-episode KH_S021_V12 --score 8.3 \
      --flaw "pacing|Short 63s quá ngưỡng 58s|Cắt gọn kịch bản xuống <= 235 từ để rơi đúng 52–58s|HIGH" \
      --flaw "script|Thiếu câu hỏi chia 2 phe|Kết 1,5s cuối bằng Identity Split 2 lựa chọn cụ thể|MEDIUM" \
      --flaw "visual|Clip mở đầu hơi tối|Ưu tiên clip 1080p ánh sáng rõ và khớp bối cảnh Việt Nam|MEDIUM"
"""
import argparse
import hashlib
import json
import re
import statistics
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_DIR = ROOT / "02_HE_THONG"
TOKENS_PATH = SYS_DIR / "config" / "design_tokens.json"

VALID_CATEGORIES = ("visual", "audio", "script", "pacing", "thumbnail", "culture", "youtube_data", "tech")
VALID_SEVERITIES = ("HIGH", "MEDIUM", "LOW")

# Legacy boilerplate lines already centralized in V12_MASTER_CONSTITUTION.md (avoid bloating per-channel active memory)
BOILERPLATE_MARKERS = (
    "THUMBNAIL 100% ẢNH CHỤP THỰC TẾ — CẤM DÙNG HÌNH VẼ CODE",
    "V11.0 LUỒNG KHUNG HÌNH MƯỢT LIÊN KẾT × KHO 180+",
    "MÔ HÌNH CODE CHUẨN STUDIO CHÂN THỰC — CẤM TUYỆT ĐỐI CODE SƠ SÀI",
    "Giữ chặt dấu ấn độc bản",
    "Nhịp thị giác sống động:",
    "Khớp 100% giữa tai nghe và mắt thấy:",
    "Tuân thủ tuyệt đối `V12_MASTER_CONSTITUTION.md`",
    "Phụ đề 1 HÀNG NGẮN GỌN chuẩn YouTube Shorts",
)


def smart_truncate(s: str, max_len: int) -> str:
    txt = (s or "").strip()
    if len(txt) <= max_len:
        return txt
    cut = txt[: max_len - 1].rsplit(" ", 1)[0].rstrip(" ,;:-(")
    # Close dangling backticks if odd count
    if cut.count("`") % 2 == 1:
        cut = cut.rsplit("`", 1)[0].rstrip(" ,;:-(")
    return cut + "…"


def now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


def today_str() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def load_tokens() -> dict:
    return json.loads(TOKENS_PATH.read_text(encoding="utf-8"))


def normalize_text(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-zA-Z0-9À-ỹ]+", " ", (s or "").lower())).strip()


def token_set(s: str) -> set[str]:
    return {w for w in normalize_text(s).split() if len(w) >= 3}


def jaccard_sim(a: str, b: str) -> float:
    sa, sb = token_set(a), token_set(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def infer_category(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ("thumbnail", "ảnh bìa", "ctr", "1080×1920", "1280×720")):
        return "thumbnail"
    if any(k in t for k in ("giọng", "tts", "lufs", "bgm", "nhạc nền", "foley", "âm thanh", "sidechain", "atempo")):
        return "audio"
    if any(k in t for k in ("thời lượng", "giây", "nhịp", "tốc độ", "w/s", "58s", "60s", "75s", "loop")):
        return "pacing"
    if any(k in t for k in ("việt nam", "châu âu", "tây", "dubai", "bản sắc", "gần gũi")):
        return "culture"
    if any(k in t for k in ("ffmpeg", "cfr", "fps", "rgba", "crop", "wikimedia", "url", "srt", "qa_check")):
        return "tech"
    if any(k in t for k in ("kịch bản", "hook", "câu hỏi", "bình luận", "outro", "liệt kê", "thứ nhất")):
        return "script"
    if any(k in t for k in ("mô hình", "pbr", "x-ray", "cutout", "sticker", "meme", "ánh sáng", "màu", "phông", "chữ", "clip", "ảnh")):
        return "visual"
    return "visual"


def short_hash(s: str) -> str:
    return hashlib.sha1(normalize_text(s).encode("utf-8")).hexdigest()[:6].upper()


def load_db(ch_code: str, ch_dir: Path, name_vi: str) -> dict:
    db_path = ch_dir / "HOC_TAP" / "learning_db.json"
    if db_path.exists():
        return json.loads(db_path.read_text(encoding="utf-8"))
    return {
        "version": "12.0-V3",
        "channel": ch_code,
        "name_vi": name_vi,
        "updated_at": now_iso(),
        "episodes_logged": [],
        "lessons": [],
        "youtube_signals": {},
    }


def save_db(ch_dir: Path, db: dict) -> Path:
    ht = ch_dir / "HOC_TAP"
    ht.mkdir(parents=True, exist_ok=True)
    db["updated_at"] = now_iso()
    db_path = ht / "learning_db.json"
    db_path.write_text(json.dumps(db, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return db_path


def find_matching_lesson(db: dict, key: str | None, title: str, rule: str, category: str) -> dict | None:
    if key:
        for ls in db["lessons"]:
            if ls.get("key") == key:
                return ls
    combined = f"{title} {rule}"
    for ls in db["lessons"]:
        if ls.get("category") != category:
            continue
        if jaccard_sim(combined, f"{ls.get('title', '')} {ls.get('rule', '')}") >= 0.45:
            return ls
    return None


def upsert_lesson(
    db: dict,
    *,
    category: str,
    title: str,
    rule: str,
    severity: str = "MEDIUM",
    source: str = "episode_critique",
    evidence: str = "",
    key: str | None = None,
    force_status: str | None = None,
    increment_occ: bool = True,
) -> dict:
    ch = db["channel"]
    cat = category if category in VALID_CATEGORIES else infer_category(f"{title} {rule}")
    sev = severity.upper() if severity.upper() in VALID_SEVERITIES else "MEDIUM"
    clean_title = smart_truncate(title, 110)
    clean_rule = smart_truncate(rule, 380)

    existing = find_matching_lesson(db, key, clean_title, clean_rule, cat)
    if existing:
        existing["title"] = clean_title
        existing["rule"] = clean_rule
        existing["last_seen"] = today_str()
        if severity_rank(sev) > severity_rank(existing.get("severity", "LOW")):
            existing["severity"] = sev
        if evidence and evidence not in existing.get("evidence", []):
            existing.setdefault("evidence", []).append(evidence)
        if increment_occ:
            existing["occurrences"] = int(existing.get("occurrences", 1)) + 1
            existing["clean_streak"] = 0
            # Re-open if previously fixed
            if existing.get("status") == "VERIFIED_FIXED":
                existing["status"] = "ACTIVE"
        if force_status:
            existing["status"] = force_status
        else:
            occ = int(existing.get("occurrences", 1))
            if (occ >= 2 and existing.get("severity") == "HIGH") or occ >= 3:
                existing["status"] = "HARD_BLOCK"
            elif existing.get("status") == "NEW":
                existing["status"] = "ACTIVE"
        return existing

    lid = f"{ch}-{key}" if key else f"{ch}-{short_hash(clean_title + clean_rule)}"
    status = force_status or ("HARD_BLOCK" if (sev == "HIGH" and source == "owner_feedback") else "ACTIVE")
    entry = {
        "id": lid,
        "key": key,
        "category": cat,
        "title": clean_title,
        "rule": clean_rule,
        "status": status,
        "severity": sev,
        "source": source,
        "occurrences": 1,
        "clean_streak": 0,
        "first_seen": today_str(),
        "last_seen": today_str(),
        "evidence": [evidence] if evidence else [],
    }
    db["lessons"].append(entry)
    return entry


def severity_rank(sev: str) -> int:
    return {"HIGH": 3, "MEDIUM": 2, "LOW": 1}.get(sev.upper(), 1)


def migrate_from_bai_hoc_md(db: dict, ch_dir: Path) -> int:
    """Parse existing channel-specific craft lessons & episode history from BAI_HOC_KENH.md."""
    md_path = ch_dir / "BAI_HOC_KENH.md"
    if not md_path.exists():
        return 0
    lines = md_path.read_text(encoding="utf-8").splitlines()
    added = 0

    in_sec1 = False
    in_sec2 = False
    logged_eps = {e["episode"] for e in db.get("episodes_logged", [])}

    for ln in lines:
        s = ln.strip()
        if s.startswith("## 1."):
            in_sec1, in_sec2 = True, False
            continue
        if s.startswith("## 2."):
            in_sec1, in_sec2 = False, True
            continue
        if s == "---":
            in_sec1 = False
            continue

        if in_sec1 and s.startswith("- "):
            body = s[2:].strip()
            if any(m in body for m in BOILERPLATE_MARKERS):
                continue
            # Extract **Title:** Rule
            m = re.match(r"^\*\*(.+?)\*\*:?\s*(.*)$", body)
            if m:
                title = m.group(1).rstrip(":：").strip()
                rule = m.group(2).strip() or title
            else:
                title = body[:65]
                rule = body
            cat = infer_category(body)
            sev = "HIGH" if any(k in body.lower() for k in ("cấm", "tuyệt đối", "chủ kênh", "bắt buộc", "nghiêm cấm")) else "MEDIUM"
            src = "owner_feedback" if "chủ kênh" in body.lower() else "migrated_md"
            key = f"MD_{short_hash(title)}"
            ex = find_matching_lesson(db, key, title, rule, cat)
            if not ex:
                upsert_lesson(
                    db, category=cat, title=title, rule=rule,
                    severity=sev, source=src, evidence="BAI_HOC_KENH.md#Sec1",
                    key=key, increment_occ=False,
                )
                added += 1

        if in_sec2 and s.startswith("### Tập "):
            # Parse episode header: ### Tập `KH_LONG_10_V11` (... 2026-12-16 ... **9,8/10**)
            ep_m = re.search(r"`([A-Z0-9_]+)`", s)
            dt_m = re.search(r"(20\d\d-\d\d-\d\d)", s)
            sc_m = re.search(r"(\d+[.,]\d+)/10", s)
            if ep_m:
                ep = ep_m.group(1)
                if ep not in logged_eps:
                    db.setdefault("episodes_logged", []).append({
                        "episode": ep,
                        "date": dt_m.group(1) if dt_m else "",
                        "score_legacy": float(sc_m.group(1).replace(",", ".")) if sc_m else None,
                        "source": "migrated_md",
                    })
                    logged_eps.add(ep)

    return added


def ingest_youtube_crawl(db: dict, ch_dir: Path) -> int:
    """Ingest real YouTube metrics from HOC_TAP/yt_crawl_data.json into structured signals & active lessons."""
    crawl_p = ch_dir / "HOC_TAP" / "yt_crawl_data.json"
    if not crawl_p.exists():
        return 0
    data = json.loads(crawl_p.read_text(encoding="utf-8"))
    own = data.get("own_videos", [])
    comps = data.get("competitors", [])

    shorts = [v for v in own if v.get("format") == "SHORT"]
    longs = [v for v in own if v.get("format") == "LONG"]

    signals = {
        "crawled_at": data.get("crawled_at", ""),
        "my_channel_url": data.get("my_channel_url", ""),
        "own_videos_count": len(own),
        "shorts_count": len(shorts),
        "longs_count": len(longs),
        "shorts_median_views": int(statistics.median([v["views"] for v in shorts])) if shorts else 0,
        "longs_median_views": int(statistics.median([v["views"] for v in longs])) if longs else 0,
        "winning_video": None,
        "fastest_video": None,
        "competitor_top_outlier": None,
        "bottlenecks": [],
    }
    updates = 0

    if own:
        top1 = own[0]
        fastest = max(own, key=lambda x: x.get("views_per_day", 0))
        signals["winning_video"] = {
            "title": top1["title"], "views": top1["views"],
            "views_per_day": top1.get("views_per_day", 0), "format": top1["format"],
        }
        signals["fastest_video"] = {
            "title": fastest["title"], "views": fastest["views"],
            "views_per_day": fastest.get("views_per_day", 0), "format": fastest["format"],
        }

        # Rule 1: Shorts duration > 61s bottleneck
        if shorts:
            over60 = [v for v in shorts if float(v.get("duration_s", 0)) > 61.0]
            ratio = len(over60) / len(shorts)
            if ratio >= 0.4:
                sev = "HIGH"
                force_st = "HARD_BLOCK" if ratio >= 0.7 else "ACTIVE"
                signals["bottlenecks"].append(f"{len(over60)}/{len(shorts)} Shorts dài > 61s làm hụt retention.")
                upsert_lesson(
                    db,
                    category="pacing",
                    title=f"Khóa thời lượng Shorts 48–58s (đang có {len(over60)}/{len(shorts)} tập > 61s)",
                    rule=f"Dữ liệu kênh thật cho thấy các Short 65–75s tụt view rõ rệt so với tập ≤ 60s. Ép kịch bản gọn 205–235 từ, cắt nhịp gãy gọn đúng 48–58s để bật Seamless Loop!",
                    severity=sev,
                    source="youtube_crawl",
                    evidence=f"yt_crawl:{data.get('crawled_at', '')[:10]}",
                    key="YT_SHORT_OVER_60S",
                    force_status=force_st,
                    increment_occ=False,
                )
                updates += 1

        # Rule 2: Low comment rate -> Identity Split ending
        avg_cmt = sum(int(v.get("comment_count", 0)) for v in own[:8]) / max(1, len(own[:8]))
        if avg_cmt < 1.5:
            signals["bottlenecks"].append(f"Bình luận rất thấp ({avg_cmt:.1f}/video) — cần kích hoạt kết tranh luận Identity Split.")
            upsert_lesson(
                db,
                category="script",
                title="Bật Bẫy Bình Luận 2 Phe (Identity Split) ở 1,5s cuối",
                rule="Kênh thật đang gần như 0 bình luận; bỏ câu kết đóng/kêu gọi sáo rỗng, thay bằng 1 câu hỏi chia 2 phe trực diện gắn trải nghiệm đời thực (VD: 'Phe A hay Phe B?') để kéo comment tự nhiên.",
                severity="MEDIUM",
                source="youtube_crawl",
                evidence=f"yt_crawl:{data.get('crawled_at', '')[:10]}",
                key="YT_LOW_COMMENTS",
                increment_occ=False,
            )
            updates += 1

        # Rule 3: Long high like-rate but low views -> CTR / Shorts->Long bridge
        if longs:
            ctr_gap = [v for v in longs if (v.get("like_rate_pct") or 0) >= 3.0 and v["views"] < 300]
            if ctr_gap:
                v0 = ctr_gap[0]
                signals["bottlenecks"].append(f"Long '{v0['title'][:40]}…' Like {v0['like_rate_pct']}% nhưng mới {v0['views']} view → nút thắt CTR & Related Video.")
                upsert_lesson(
                    db,
                    category="thumbnail",
                    title="Đột phá CTR Video Dài & Gắn Cầu Nối Related Video từ Shorts",
                    rule=f"Video Long '{v0['title'][:42]}' có Like {v0['like_rate_pct']}% (nội dung tốt) nhưng chỉ {v0['views']} view → tập trung tăng độ sốc thị giác Thumbnail 16:9 (1–3 chữ lớn) và gắn Related Video kéo traffic từ Shorts.",
                    severity="HIGH",
                    source="youtube_crawl",
                    evidence=f"yt_crawl:{data.get('crawled_at', '')[:10]}",
                    key="YT_LONG_CTR_GAP",
                    increment_occ=False,
                )
                updates += 1

        # Rule 4: Winning Vietnam-First / Velocity pattern
        if fastest["views_per_day"] >= 200:
            upsert_lesson(
                db,
                category="youtube_data",
                title=f"Nhân bản công thức thắng ({fastest['views_per_day']} view/ngày)",
                rule=f"Video '{fastest['title']}' đang kéo {fastest['views_per_day']} view/ngày ({fastest['views']:,} view) — ưu tiên các chủ đề sát đời sống Việt Nam, có con số/nghịch lý trực diện tương tự để nhân đà đề xuất.",
                severity="MEDIUM",
                source="youtube_crawl",
                evidence=f"yt_crawl:{data.get('crawled_at', '')[:10]}",
                key="YT_WINNING_FORMULA",
                increment_occ=False,
            )
            updates += 1

    # Competitor top outlier
    best_out = None
    for cr in comps:
        vids = cr.get("videos", [])
        if not vids:
            continue
        med = max(1, int(statistics.median([v["views"] for v in vids])))
        for v in vids:
            ratio = round(v["views"] / med, 2)
            if not best_out or ratio > best_out["ratio"]:
                best_out = {
                    "competitor": cr["name"], "ratio": ratio,
                    "views": v["views"], "title": v["title"], "url": v["url"],
                }
    if best_out:
        signals["competitor_top_outlier"] = best_out

    # Rule 5 (V12.1): Ingest real YouTube Studio CSV CTR & Average % Viewed if present!
    csv_rows = data.get("studio_csv_rows", []) or []
    def _parse_f(v) -> float:
        s = str(v or "").strip().replace("%", "").replace(" ", "").replace(",", ".")
        try:
            return float(s)
        except ValueError:
            return 0.0
    if csv_rows:
        ctrs = [_parse_f(r.get("ctr_pct")) for r in csv_rows if _parse_f(r.get("ctr_pct")) > 0]
        rets = [_parse_f(r.get("avg_pct_viewed")) for r in csv_rows if _parse_f(r.get("avg_pct_viewed")) > 0]
        if ctrs:
            avg_ctr = round(sum(ctrs) / len(ctrs), 2)
            signals["studio_avg_ctr_pct"] = avg_ctr
            if avg_ctr < 4.0:
                signals["bottlenecks"].append(f"CTR trung bình Studio CSV thấp ({avg_ctr}% < 4.0%) — cần nâng cấp Thumbnail & Tiêu đề!")
                upsert_lesson(
                    db, category="thumbnail",
                    title=f"Nâng cấp Thumbnail CTR từ dữ liệu Studio ({avg_ctr}% < 4,0%)",
                    rule="CTR trung bình thực tế trên YouTube Studio dưới 4,0% — tăng độ tương phản ảnh chụp thật 100%, giảm chữ còn 1–3 từ cực đại, kiểm độ rõ ở cỡ mobile 168×94px.",
                    severity="HIGH", source="youtube_crawl",
                    evidence=f"studio_csv:{data.get('crawled_at', '')[:10]}",
                    key="YT_STUDIO_LOW_CTR", increment_occ=False,
                )
                updates += 1
        if rets:
            avg_ret = round(sum(rets) / len(rets), 1)
            signals["studio_avg_pct_viewed"] = avg_ret
            if avg_ret < 55.0:
                signals["bottlenecks"].append(f"% xem trung bình Studio CSV thấp ({avg_ret}% < 55%) — tối ưu Hook 2,5s & nhịp Sawtooth!")
                upsert_lesson(
                    db, category="pacing",
                    title=f"Cải thiện giữ chân từ dữ liệu Studio ({avg_ret}% < 55%)",
                    rule="Phần trăm xem trung bình thực tế dưới 55% — cắt bỏ mọi câu dẫn dài ở 3 giây đầu, đẩy hình ảnh bất ngờ + mô hình giải thích sớm hơn và thêm điểm Re-Hook mỗi 12–15 giây.",
                    severity="HIGH", source="youtube_crawl",
                    evidence=f"studio_csv:{data.get('crawled_at', '')[:10]}",
                    key="YT_STUDIO_LOW_RETENTION", increment_occ=False,
                )
                updates += 1

    db["youtube_signals"] = signals
    return updates


def record_episode_critique(db: dict, episode: str, score: float, flaws: list[str]) -> dict:
    """
    Record an honest post-episode review (V12 PART H: >= 3 real flaws required).
    Idempotent on re-running the same episode (prevents duplicate logs & double clean_streak inflation!).
    """
    if len(flaws) < 3:
        raise ValueError(f"V12 PART H violation: must record >= 3 real flaws per episode (got {len(flaws)}).")
    if score > 9.5:
        print(f"[WARN] Score {score}/10 is unusually high under V12 strict market calibration (8.0=publishable, 8.5=strong, 9.0+=rare).", file=sys.stderr)

    logged = db.setdefault("episodes_logged", [])
    already_idx = next((i for i, e in enumerate(logged) if e.get("episode") == episode), None)
    is_update = already_idx is not None

    touched_ids = set()
    for raw in flaws:
        parts = [p.strip() for p in raw.split("|")]
        if len(parts) >= 3:
            cat, title, rule = parts[0].lower(), parts[1], parts[2]
            sev = parts[3].upper() if len(parts) >= 4 else "MEDIUM"
        else:
            title = raw.strip()[:70]
            rule = raw.strip()
            cat = infer_category(rule)
            sev = "MEDIUM"
        ls = upsert_lesson(
            db, category=cat, title=title, rule=rule,
            severity=sev, source="episode_critique", evidence=episode,
            increment_occ=not is_update,
        )
        touched_ids.add(ls["id"])

    # Advance clean_streak ONLY on first-time recording of this episode (never double-count on update!)
    graduated = []
    if not is_update:
        for ls in db["lessons"]:
            if ls["id"] in touched_ids:
                continue
            if ls.get("source") == "youtube_crawl":
                continue
            if ls.get("status") in ("ACTIVE", "HARD_BLOCK"):
                ls["clean_streak"] = int(ls.get("clean_streak", 0)) + 1
                if ls["clean_streak"] >= 3:
                    ls["status"] = "VERIFIED_FIXED"
                    ls["fixed_at"] = today_str()
                    graduated.append(ls["id"])

    rec = {
        "episode": episode,
        "date": today_str(),
        "score": round(score, 2),
        "flaws_count": len(flaws),
        "flaw_ids": sorted(touched_ids),
        "graduated_fixed": graduated,
        "source": "v12_record_episode",
    }
    if is_update:
        logged[already_idx] = rec
    else:
        logged.append(rec)
    return {"touched": sorted(touched_ids), "graduated": graduated, "updated_existing": is_update}


def lesson_priority_key(ls: dict) -> tuple:
    st_rank = {"HARD_BLOCK": 4, "ACTIVE": 3, "NEW": 2, "VERIFIED_FIXED": 0}.get(ls.get("status", "ACTIVE"), 1)
    src_rank = {"youtube_crawl": 4, "owner_feedback": 3, "episode_critique": 2, "migrated_md": 1}.get(ls.get("source", ""), 1)
    sev_r = severity_rank(ls.get("severity", "MEDIUM"))
    occ = int(ls.get("occurrences", 1))
    return (-st_rank, -src_rank, -sev_r, -occ, ls.get("last_seen", ""))


def write_active_lessons_md(ch_dir: Path, db: dict, max_rules: int = 7) -> Path:
    """Generate compact, high-signal HOC_TAP/ACTIVE_LESSONS.md injected into channel GEMINI.md/CLAUDE.md."""
    ch = db["channel"]
    name_vi = db.get("name_vi", ch)
    active_pool = [ls for ls in db.get("lessons", []) if ls.get("status") in ("HARD_BLOCK", "ACTIVE", "NEW")]
    fixed_pool = [ls for ls in db.get("lessons", []) if ls.get("status") == "VERIFIED_FIXED"]
    active_pool.sort(key=lesson_priority_key)
    top_rules = active_pool[:max_rules]

    hb_count = sum(1 for ls in active_pool if ls.get("status") == "HARD_BLOCK")
    yt = db.get("youtube_signals") or {}

    lines = [
        f"# BÀI HỌC CHỦ ĐỘNG ĐANG KÍCH HOẠT — {ch} ({name_vi})",
        "",
        f"> **Tự động sinh bởi `self_learning_engine.py`** · Cập nhật: `{now_iso()[:16]}` · "
        f"Đang kích hoạt: `{len(active_pool)}` (`{hb_count}` `HARD_BLOCK`) · Đã sửa dứt điểm: `{len(fixed_pool)}` · "
        f"Hiển thị top `{len(top_rules)}` quy tắc sắc bén nhất cho tập kế tiếp.",
        "",
        f"## Top {len(top_rules)} Quy Tắc Tự Học Ưu Tiên Cao Nhất (Bắt buộc áp dụng ở tập tới)",
    ]

    if top_rules:
        for ls in top_rules:
            tag = "🚫 HARD_BLOCK" if ls["status"] == "HARD_BLOCK" else (
                "📊 YT_DATA" if ls["source"] == "youtube_crawl" else "⚡ ACTIVE"
            )
            occ_txt = f" · tái phạm {ls['occurrences']}×" if ls.get("occurrences", 1) >= 2 else ""
            lines.append(
                f"- **[{tag} · `{ls['category']}`{occ_txt}] {ls['title']}:** {ls['rule']}"
            )
    else:
        lines.append("- *(Chưa có lỗi tồn đọng — duy trì chuẩn Hiến Pháp V12 và ghi nhận ≥ 3 lỗi thật sau tập kế tiếp!)*")

    if yt.get("own_videos_count"):
        win = yt.get("winning_video") or {}
        fast = yt.get("fastest_video") or {}
        comp = yt.get("competitor_top_outlier") or {}
        lines += [
            "",
            "## Tín Hiệu Thật Từ Kênh YouTube (Cập nhật từ `yt_crawl_data.json`)",
            f"- **Trung vị kênh:** Shorts `{yt.get('shorts_median_views', 0):,}` view ({yt.get('shorts_count', 0)} tập) · Long `{yt.get('longs_median_views', 0):,}` view ({yt.get('longs_count', 0)} tập).",
        ]
        if fast.get("title"):
            lines.append(f"- **Tốc độ nóng nhất:** *{fast['title']}* (`{fast.get('views_per_day', 0)}` view/ngày · `{fast.get('views', 0):,}` view).")
        if comp.get("title"):
            lines.append(f"- **Outlier đối thủ ({comp['competitor']} · `{comp['ratio']}×`):** *{comp['title']}* (`{comp['views']:,}` view).")
    else:
        lines += [
            "",
            "## Tín Hiệu Thật Từ Kênh YouTube",
            f"- *(Chưa có dữ liệu cào thật — dán link kênh vào `CONFIG/channel_links.json` rồi chạy `yt_channel_crawler.py --channel {ch}` + `self_learning_engine.py --channel {ch} --ingest-crawl`.)*",
        ]

    if fixed_pool:
        lines += ["", f"## Đã Sửa Dứt Điểm (`VERIFIED_FIXED` · {len(fixed_pool)} mục)"]
        for ls in fixed_pool[-5:]:
            lines.append(f"- ✅ ~~{ls['title']}~~ *(sạch qua `{ls.get('clean_streak', 3)}` tập liên tiếp)*")

    out_p = ch_dir / "HOC_TAP" / "ACTIVE_LESSONS.md"
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_p


def print_status(ch_code: str, db: dict):
    ls_list = db.get("lessons", [])
    hb = [l for l in ls_list if l["status"] == "HARD_BLOCK"]
    act = [l for l in ls_list if l["status"] in ("ACTIVE", "NEW")]
    fix = [l for l in ls_list if l["status"] == "VERIFIED_FIXED"]
    yt_cnt = (db.get("youtube_signals") or {}).get("own_videos_count", 0)
    print(f"[{ch_code}] episodes={len(db.get('episodes_logged', []))} | HARD_BLOCK={len(hb)} | ACTIVE={len(act)} | VERIFIED_FIXED={len(fix)} | YT_crawled={yt_cnt}")
    for l in hb:
        print(f"   🚫 [{l['id']}] ({l['category']}) {l['title']}")


def main():
    ap = argparse.ArgumentParser(description="V12/V3 Self-Learning Engine for 10 YouTube Channels")
    ap.add_argument("--channel", required=True, help="Channel code (KH..MB) or ALL")
    ap.add_argument("--migrate", action="store_true", help="Migrate BAI_HOC_KENH.md + ingest yt_crawl_data.json + build ACTIVE_LESSONS.md")
    ap.add_argument("--ingest-crawl", action="store_true", help="Ingest latest HOC_TAP/yt_crawl_data.json & rebuild ACTIVE_LESSONS.md")
    ap.add_argument("--record-episode", default="", help="Episode ID for post-episode honest review (e.g. KH_S021_V12)")
    ap.add_argument("--score", type=float, default=8.0, help="Strict market-calibrated score (e.g. 8.2)")
    ap.add_argument("--flaw", action="append", default=[], help="Real flaw: 'category|title|rule|severity' (repeat >= 3 times)")
    ap.add_argument("--status", action="store_true", help="Print lifecycle summary")
    args = ap.parse_args()

    tokens = load_tokens()
    codes = list(tokens["channels"].keys()) if args.channel.upper() == "ALL" else [args.channel.upper()]

    for code in codes:
        info = tokens["channels"][code]
        ch_dir = ROOT / info["dir"]
        db = load_db(code, ch_dir, info["name_vi"])

        changed = False
        if args.migrate:
            n_md = migrate_from_bai_hoc_md(db, ch_dir)
            n_yt = ingest_youtube_crawl(db, ch_dir)
            changed = True
            print(f"[MIGRATE {code}] +{n_md} channel lessons from BAI_HOC_KENH.md, +{n_yt} YouTube signals")

        if args.ingest_crawl and not args.migrate:
            n_yt = ingest_youtube_crawl(db, ch_dir)
            changed = True
            print(f"[INGEST-CRAWL {code}] synced {n_yt} YouTube crawl signals")

        if args.record_episode:
            if args.channel.upper() == "ALL":
                ap.error("--record-episode requires a single channel code, not ALL")
            res = record_episode_critique(db, args.record_episode, args.score, args.flaw)
            changed = True
            print(f"[RECORD {code} · {args.record_episode}] score={args.score}/10 | touched={res['touched']} | graduated_fixed={res['graduated']}")

        if changed:
            save_db(ch_dir, db)
            out_md = write_active_lessons_md(ch_dir, db)
            print(f"  -> saved learning_db.json & {out_md.relative_to(ROOT)}")

        if args.status or not changed:
            print_status(code, db)


if __name__ == "__main__":
    main()
