#!/usr/bin/env python3
"""V12.0 master sync — 2-Week Rolling Sprint (2026-12-20). Run after every episode/batch:

    python3 02_HE_THONG/tools/sync_all.py

Steps
1. Validate and load the 10 × 8 (80-episode) 2-Week Rolling Sprint JSONs in 02_HE_THONG/roadmap_2tuan/
   plus historical DONE counts from 02_HE_THONG/roadmap/*_500.json.
2. Rebuild & verify the 11 Word files, 11 Markdown files, and 10 LICH_NOI_DUNG.json via build_word_2tuan.py.
3. Write owner-facing files (Vietnamese): 00_HUONG_DAN_THU_MUC.txt, 00_MO_TAI_DAY.html.
4. Write AI-facing files (English): 02_HE_THONG/rules/READ_ME_FIRST.md and the live status block in AI_HANDOVER.md.
5. Regenerate AI instruction files + skills + Claude Projects pack (sync_ai_files.py).
6. Mirror active 2-week sprint & calendar data into owner's app (sync_to_app.py).
7. Final V12 audits (structure, 2-week Word/MD/JSON integrity, FAT32 4 GB limit, Antigravity rule-file sizes).
"""
import json
import subprocess
import sys
import zipfile
from pathlib import Path

from lxml import etree

SYS = Path(__file__).resolve().parents[1]          # 02_HE_THONG
ROOT = SYS.parent
TOOLS = SYS / "tools"
RULES = SYS / "rules"
ROADMAP_HIST = SYS / "roadmap"
ROADMAP_2W = SYS / "roadmap_2tuan"
TOKENS = json.loads((SYS / "config" / "design_tokens.json").read_text(encoding="utf-8"))
VERSION, DATE_ISO, DATE_VI = "12.0", "2026-12-20", "20/12/2026"

ORDERED_CHANNELS = [("01", "KH"), ("02", "LS"), ("03", "SH"), ("04", "LK"), ("05", "TC"),
                    ("06", "TT"), ("07", "SA"), ("08", "TN"), ("09", "QL"), ("10", "MB")]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
FAT32_LIMIT = 4 * 1024 ** 3 - 1
RULE_FILE_LIMIT = 24_000  # Antigravity per-file rule cap (bytes)


def run(script: str, *args: str):
    print(f"\n--- RUNNING {script} {' '.join(args)} ---")
    subprocess.run([sys.executable, str(TOOLS / script), *args], check=True)


def is_done(e: dict) -> bool:
    return str(e.get("status", "")).startswith("DONE")


def track(code: str) -> str:
    return TOKENS["channels"][code].get("monetization_track", "YPP")


def load_sprint_roadmaps() -> dict:
    return {
        code: json.loads((ROADMAP_2W / f"{idx}_{code}_2TUAN.json").read_text(encoding="utf-8"))
        for idx, code in ORDERED_CHANNELS
    }


def load_historical_done() -> dict[str, int]:
    hist = {}
    for idx, code in ORDERED_CHANNELS:
        p = ROADMAP_HIST / f"{idx}_{code}_500.json"
        if p.exists():
            data = json.loads(p.read_text(encoding="utf-8"))
            hist[code] = sum(1 for e in data.get("episodes", []) if is_done(e))
        else:
            hist[code] = 0
    return hist


def write_owner_files(sprint_data: dict, hist_done: dict[str, int]):
    ypp = ", ".join(c for _, c in ORDERED_CHANNELS if track(c) == "YPP")
    aff = ", ".join(c for _, c in ORDERED_CHANNELS if track(c) == "AFF")
    first_meta = next(iter(sprint_data.values()))
    sprint_window = first_meta.get("period", "20/12/2026 – 02/01/2027")
    sprint_name = f"Sprint 2 Tuần ({sprint_window})"
    total_sprint = sum(len(sprint_data[c]["episodes"]) for _, c in ORDERED_CHANNELS)
    total_sprint_done = sum(sum(1 for e in sprint_data[c]["episodes"] if is_done(e)) for _, c in ORDERED_CHANNELS)
    total_hist = sum(hist_done.values())

    # 00_HUONG_DAN_THU_MUC.txt
    (ROOT / "00_HUONG_DAN_THU_MUC.txt").write_text(f"""HƯỚNG DẪN THƯ MỤC — HỆ THỐNG 10 KÊNH HYBRID EXPLAINER PHI-AI · CHUẨN V{VERSION} ({DATE_VI})

Chế độ vận hành: LỘ TRÌNH CUỐN CHIẾU 2 TUẦN ({sprint_window}) · 10 kênh × 8 tập/2 tuần = {total_sprint} tập (60 Short + 20 Long) · đã xong Sprint: {total_sprint_done}/{total_sprint} (lịch sử trước đó: {total_hist} tập).
- Vì sao chuyển từ lộ trình 500 tập sang Sprint 2 tuần cuốn chiếu: bám sát 100% sự kiện thực tế, thời tiết, chi phí sinh hoạt, xu hướng & quy định mới tại Việt Nam, không bị loãng chủ đề hay lỗi thời; hết mỗi 2 tuần nạp dữ liệu YouTube Analytics để lên Sprint 2 tuần kế tiếp.
- Chuẩn V{VERSION} (áp dụng toàn bộ 10 kênh · Short & Long): 10 Studio độc bản × Hybrid Explainer (~55–60% video/ảnh quay thật HD không lặp + ~35–40% mô hình code 24fps/30fps sub-pixel phi-AI đồng bộ ánh sáng video thật) × Giọng gemini-3.1-flash-tts-preview 1,00× (1 model xuyên suốt, cấm atempo < 0,95) × Căn từng từ bằng faster-whisper large-v3-turbo × Phụ đề 1 dòng gọn YouTube (Soft CC Long) × Thumbnail ảnh thật 100% CTR ≥ 9.5/10 × Bản quyền 3 tầng × 5 Đợt cân bằng (20%/đợt).
- Kênh kiếm tiền YouTube (chỉ đăng YouTube): {ypp}.
- Kênh Affiliate (đang giai đoạn Xây kênh — chưa gắn link): {aff}.

TẦNG GỐC
- 00_HUONG_DAN_THU_MUC.txt ............ file này
- 00_MO_TAI_DAY.html ................... bảng điều khiển mở bằng trình duyệt
- 00_LO_TRINH_2_TUAN_10_KENH.docx/.md .. tổng quan Sprint 2 tuần (80 tập / 10 kênh, kèm kịch bản khung)
- 00_QUY_CHUAN_TONG_THE.docx ........... bản Word gộp bộ quy chuẩn hệ thống V{VERSION}
- 00_DANH_SACH_KENH_YOUTUBE_VI_EN.md ... link 10 kênh VI/EN
- 00_KE_HOACH_AFFILIATE_MB_LK_SA.md .... kế hoạch lộ trình 3 kênh Affiliate
- 00_ANALYTICS_YOUTUBE/ ................ thả file CSV YouTube Studio để AI phân tích
- GEMINI.md / AGENTS.md ................ chỉ dẫn V{VERSION} cho Antigravity (tự động nạp)
- CLAUDE.md ............................ chỉ dẫn V{VERSION} cho Claude (tự động nạp)
- AI_HANDOVER.md ....................... bàn giao trạng thái V{VERSION} cho AI
- .agents/skills/ ...................... 10 skill kênh V{VERSION} cho Antigravity

01_KENH/<MÃ>_<TÊN>/  (10 kênh — đồng bộ chuẩn V{VERSION})
- KICH_BAN_V12/ ........................ Kịch bản V{VERSION} chi tiết từng tập (<MÃ_TẬP>_V12/)
- SAN_PHAM_DANG/ ....................... Thành phẩm sẵn sàng đăng YouTube (xóa tự do sau khi đăng)
- CONFIG/ .............................. channel_profile.json, channel_links.json, content_playbook_v3.md
- HOC_TAP/ ............................. ACTIVE_LESSONS.md, ANALYTICS_CSV/, learning_db.json
- TAI_LIEU_WORD/<MÃ>_LO_TRINH_KICH_BAN_2_TUAN.docx ... File Word lộ trình & kịch bản chi tiết 2 tuần (8 tập: 6 Short + 2 Long)
- <MÃ>_LO_TRINH_2_TUAN.md, LICH_NOI_DUNG.json ... Lộ trình 2 tuần đồng bộ tự động (không sửa tay)
- GEMINI.md, AGENTS.md, CLAUDE.md ...... chỉ dẫn riêng kênh + bản sắc Studio & bài học tự học
- BAI_HOC_KENH.md ...................... nhật ký tự đánh giá đóng vai người xem sau từng tập
- NHAT_KY_KENH.md ...................... nhật ký sản xuất

02_HE_THONG/  (nguồn sự thật duy nhất)
- rules/ ............ V12_MASTER_CONSTITUTION.md (LUẬT CHÍNH V{VERSION}), V3_CONTENT_RETENTION_PLAYBOOK.md, OWNER_RULES.md, ...
- config/ ........... v9_channel_identities.json, audio_mix_matrix_v12.json, audio_mood_catalog.json, design_tokens.json, pronunciation_dict.json, word_template.docx
- roadmap_2tuan/ .... 10 file JSON nguồn Sprint 2 tuần (<NN>_<MÃ>_2TUAN.json) + bản sao WORD_DOCX/
- roadmap/ .......... kho lịch sử các tập cũ (206 tập đã dựng trước Sprint 2 tuần)
- tools/ ............ generate_2week_sprint.py, build_word_2tuan.py, render_parallel_v12.mjs, word_aligner_v12.py (large-v3-turbo), soundscape_mixer_v3.py, voiceover_studio_v9.py, script_retention_lint_v3.py, qa_check.py, package_delivery_v12.py, sync_all.py, sync_ai_files.py, sync_to_app.py
- fonts/ ............ BeVietnamPro-Regular/SemiBold/Bold/ExtraBold.ttf, ...
- claude_projects_pack/<MÃ>/ ... gói tải lên Claude Projects trên web

03_TAI_SAN_KENH/ ... banner, avatar, watermark, mô tả kênh của 10 kênh
04_LUU_TRU/HO_SO_KY_THUAT/ ... kho bảo vệ bản quyền & hồ sơ kỹ thuật V{VERSION} (< 4GB/ZIP)

LỆNH NHANH CHO AI (QUY TRÌNH 5 ĐỢT CÂN BẰNG 20%/ĐỢT · LỊCH 3 SHORT + 1 LONG/TUẦN — CHUẨN V{VERSION}):
- "Chạy Đợt 1/5 tập <MÃ_TẬP> kênh <MÃ>" (Đối chiếu 2–3 video hot VN + Fact-check nguồn thật + Kịch bản V3 Retention + Storyboard Hybrid)
- "Chạy Đợt 2/5 tập <MÃ_TẬP> kênh <MÃ>" (Tuyển chọn ảnh/clip 1080p/4K VN-first không lặp + Cutout + Cooldown + Bản quyền 3 tầng)
- "Chạy Đợt 3/5 tập <MÃ_TẬP> kênh <MÃ>" (Giọng gemini-3.1-flash-tts-preview 1,00× + Soundscape 3 lớp + Căn từ faster-whisper large-v3-turbo + Kiểm tai 100%)
- "Chạy Đợt 4/5 tập <MÃ_TẬP> kênh <MÃ>" (Code mô hình giải thích đúng hệ sinh thái SDK + Dựng phim sạch + Soi Visual QA 2 vòng)
- "Chạy Đợt 5/5 tập <MÃ_TẬP> kênh <MÃ>" (Render 30fps Full-HD + Kiểm âm MP4 + Thumbnail ảnh thật + QA 6 cổng 0 FAIL + Đóng gói SAN_PHAM_DANG/ + Tự học + sync_all.py)
""", encoding="utf-8")

    # 00_MO_TAI_DAY.html
    cards = []
    for idx, code in ORDERED_CHANNELS:
        info = TOKENS["channels"][code]
        d = info["dir"]
        eps = sprint_data[code]["episodes"]
        done_sp = sum(1 for e in eps if is_done(e))
        h_done = hist_done.get(code, 0)
        badge = "Affiliate · Xây kênh" if track(code) == "AFF" else "YouTube"
        cards.append(
            f'<section style="border-top:5px solid {info["palette"]["primary_accent"]}">'
            f'<h2>{idx}. {code} — {info["name_vi"]} <span class="tag">{badge}</span></h2>'
            f'<div class="sub">{info["name_en"]} · Sprint 2 tuần: <b>{done_sp}/{len(eps)}</b> (6S + 2L) · Lịch sử: {h_done} tập</div>'
            f'<a href="{d}/TAI_LIEU_WORD/{code}_LO_TRINH_KICH_BAN_2_TUAN.docx" style="color:#0f5132;font-weight:700">📄 Word Lộ trình &amp; Kịch bản 2 tuần</a>'
            f'<a href="{d}/{code}_LO_TRINH_2_TUAN.md">📝 Lộ trình 2 tuần (.md)</a>'
            f'<a href="{d}/KICH_BAN_V12/" style="color:#b45309;font-weight:700">🎬 Kịch bản chuẩn V{VERSION}</a>'
            f'<a href="{d}/SAN_PHAM_DANG/" style="color:#0369a1;font-weight:700">🚀 Sản phẩm đăng</a>'
            f'<a href="{d}/HOC_TAP/">🧠 Học tập &amp; Cào YouTube</a>'
            f'<a href="{d}/CONFIG/channel_links.json">🔗 Link kênh YouTube</a>'
            f'<a href="{d}/NHAT_KY_KENH.md">📓 Nhật ký kênh</a>'
            f'<a href="{d}/">📂 Mở Workspace kênh</a></section>')
    html = f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hệ thống 10 kênh — Sprint 2 Tuần V{VERSION}</title>
<style>
body{{font:15px/1.55 system-ui,sans-serif;background:#f4f6f4;color:#14242b;max-width:1240px;margin:28px auto;padding:0 20px 40px}}
header{{background:#0b2027;color:#fff;padding:24px 28px;border-radius:16px;border-bottom:5px solid #ffb703;margin-bottom:22px}}
header h1{{margin:0 0 8px;font-size:24px}} header p{{margin:0;color:#d6e4e8}}
.top a{{display:inline-block;background:#163844;color:#ffe082;text-decoration:none;padding:8px 14px;border-radius:10px;font-weight:600;font-size:14px;margin:12px 8px 0 0}}
main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(275px,1fr));gap:16px}}
section{{background:#fff;border:1px solid #dce3e6;padding:18px 20px;border-radius:14px}}
h2{{font-size:18px;margin:0 0 4px}} .sub{{font-size:13px;color:#475569;margin-bottom:12px}}
.tag{{font-size:11px;background:#eef2f3;border-radius:999px;padding:2px 8px;vertical-align:middle}}
section a{{display:block;color:#0f5132;text-decoration:none;padding:5px 0;font-weight:500}}
footer{{margin-top:24px;font-size:13px;color:#64748b}}
</style></head><body>
<header><h1>Hệ thống 10 kênh — {sprint_name} · Chuẩn V{VERSION}</h1>
<p><b>{total_sprint} tập bám trend thực tế VN</b> (10 kênh × 6 Short + 2 Long · xong Sprint: <b>{total_sprint_done}/{total_sprint}</b> · lịch sử: {total_hist} tập) · Cập nhật {DATE_VI}</p>
<div class="top"><a href="00_LO_TRINH_2_TUAN_10_KENH.docx">📘 Word tổng Sprint 2 tuần (80 tập)</a><a href="00_LO_TRINH_2_TUAN_10_KENH.md">📝 Markdown tổng 2 tuần</a>
<a href="00_QUY_CHUAN_TONG_THE.docx">📙 Word quy chuẩn V{VERSION}</a><a href="00_HUONG_DAN_THU_MUC.txt">📖 Hướng dẫn thư mục</a><a href="02_HE_THONG/rules/">🤖 Luật cho AI</a></div></header>
<main>{''.join(cards)}</main>
<footer>Chuẩn V{VERSION} · Sprint cuốn chiếu 2 tuần bám sát xu hướng &amp; thực tế Việt Nam · 10 Studio độc bản · faster-whisper large-v3-turbo · Xuất gọn trong SAN_PHAM_DANG/.</footer>
</body></html>
"""
    (ROOT / "00_MO_TAI_DAY.html").write_text(html, encoding="utf-8")
    print("[OWNER FILES] 00_HUONG_DAN_THU_MUC.txt · 00_MO_TAI_DAY.html (Sprint 2 tuần)")


def write_ai_status(sprint_data: dict, hist_done: dict[str, int]):
    ypp = ", ".join(c for _, c in ORDERED_CHANNELS if track(c) == "YPP")
    aff = ", ".join(c for _, c in ORDERED_CHANNELS if track(c) == "AFF")
    first_meta = next(iter(sprint_data.values()))
    sprint_window = first_meta.get("period", "20/12/2026 – 02/01/2027")
    total_sprint = sum(len(sprint_data[c]["episodes"]) for _, c in ORDERED_CHANNELS)
    total_sprint_done = sum(sum(1 for e in sprint_data[c]["episodes"] if is_done(e)) for _, c in ORDERED_CHANNELS)
    total_hist = sum(hist_done.values())

    (RULES / "READ_ME_FIRST.md").write_text(f"""# READ ME FIRST — AI ROUTING GUIDE (V{VERSION} · {DATE_ISO})

Single source of truth: `02_HE_THONG/`.
- **Active Content Cadence (Owner Directive 2026-12-20 — 2-Week Rolling Sprint `{sprint_window}`):** Replaced the diluted 500-video static roadmaps with a sharp **2-Week Rolling Sprint (`10 channels × 8 episodes = {total_sprint} episodes`: `6 Shorts + 2 Longs / channel`)** grounded in live Vietnamese trends, seasonal events, and verifiable facts (`02_HE_THONG/roadmap_2tuan/<NN>_<CODE>_2TUAN.json`). Current sprint progress: `{total_sprint_done}/{total_sprint}` (historical completed before sprint: `{total_hist}` in `02_HE_THONG/roadmap/*_500.json`).
- **Active Format (V{VERSION} across ALL 10 channels · Shorts & Long):** **Tri-Layer Hybrid Explainer Cinema (`V12_MASTER_CONSTITUTION.md` + `V10_3_HYBRID_EXPLAINER_STANDARD.md`)** × **Real Competitor Benchmarking (Đợt 1/5)** × **Natural `1.00×` Expressive Single-Model Voice (`gemini-3.1-flash-tts-preview --mode paragraph`, HARD BAN `atempo < 0.95`)** × **Word-level alignment via `faster-whisper large-v3-turbo`** × **3-Layer Soundscape (`soundscape_mixer_v3.py`)** × **Anti-Repetition Vietnam-First HD Media (`media_curator_v10.py`)** × **3-Tier Copyright Shield (`copyright_audit_v10.py`)** × **5 Equal-Load Stages (`20%/stage`)** × **Viewer-POV Self-Learning (`self_learning_engine.py`)**.
- **YouTube Partner track (YouTube only):** {ypp}.
- **Affiliate track (BUILD-AUDIENCE phase — no links/cart/disclosure):** {aff}.

## Reading order
| Step | Antigravity | Claude |
|---|---|---|
| auto-loaded | root `GEMINI.md` + `AGENTS.md`, then the channel's `GEMINI.md` + `AGENTS.md` | root `CLAUDE.md`, then the channel's `CLAUDE.md` |
| 1 | **`rules/V12_MASTER_CONSTITUTION.md`** (SINGLE SOURCE OF TRUTH — OVERRIDES ALL LEGACY V5–V11 CONFLICTS!) | same |
| 2 | `rules/OWNER_RULES.md` (owner intent & verbatim directives — always) | same |
| 3 | `rules/V3_CONTENT_RETENTION_PLAYBOOK.md` & `rules/V10_3_HYBRID_EXPLAINER_STANDARD.md` | same |
| 4 | `config/v9_channel_identities.json` + `config/audio_mix_matrix_v12.json` | same |
| 5 | `rules/ANTIGRAVITY_MANUAL.md` + `rules/MASTER_STANDARD.md` | `rules/CLAUDE_PROMPT_KIT.md` + `rules/MASTER_STANDARD.md` |
| 6 | AFF channels only: `rules/AFFILIATE_HANDBOOK.md` | same |
| 7 | Active 2-Week Sprint JSON (`roadmap_2tuan/<NN>_<CODE>_2TUAN.json`), `config/pronunciation_dict.json`, channel `HOC_TAP/ACTIVE_LESSONS.md` + `NHAT_KY_KENH.md` | same |

## Folder map
- `rules/` — `V12_MASTER_CONSTITUTION.md`, `V3_CONTENT_RETENTION_PLAYBOOK.md`, `OWNER_RULES.md`, `V10_3_HYBRID_EXPLAINER_STANDARD.md`, `V10_CAPCUT_DIRECTOR_PLAYBOOK.md`, `V9_YOUTUBE_PSYCHOLOGY_STANDARD.md`, `MASTER_STANDARD.md`, `ANTIGRAVITY_MANUAL.md`, `CLAUDE_PROMPT_KIT.md`, `AFFILIATE_HANDBOOK.md`, `READ_ME_FIRST.md`
- `config/` — `v9_channel_identities.json`, `audio_mix_matrix_v12.json`, `audio_mood_catalog.json`, `design_tokens.json`, `pronunciation_dict.json`, `word_template.docx`
- `roadmap_2tuan/` — **ACTIVE** `<NN>_<CODE>_2TUAN.json` (8 episodes/channel: 6 Shorts + 2 Longs) + `WORD_DOCX/`
- `roadmap/` — Historical archive (`*_500.json`, 206 past episodes done before the 2-week rolling sprint)
- `sdk_components/` — `geo_map_v12.js`, `sdk_channels_v12.js`, `vendor/`
- `state_per_channel/` — `asset_dam_v12.sqlite` + per-channel `cooldown_<CODE>.json`
- `tools/` — `generate_2week_sprint.py`, `build_word_2tuan.py`, `render_parallel_v12.mjs`, `word_aligner_v12.py` (`large-v3-turbo`), `soundscape_mixer_v3.py`, `voiceover_studio_v9.py`, `script_retention_lint_v3.py`, `asset_dam_v12.py`, `asset_cooldown_v11.py`, `capcut_fx_engine_v10.js`, `stock_hunter_v10.py`, `media_curator_v10.py`, `copyright_audit_v10.py`, `qa_check.py`, `package_delivery_v12.py`, `self_learning_engine.py`, `sync_all.py`, `sync_ai_files.py`, `sync_to_app.py`
- Channel production folders: `01_KENH/<CODE>_<NAME>/` (`TAI_LIEU_WORD/<CODE>_LO_TRINH_KICH_BAN_2_TUAN.docx`, `<CODE>_LO_TRINH_2_TUAN.md`, `KICH_BAN_V12/`, `SAN_PHAM_DANG/`, `CONFIG/`, `HOC_TAP/`).
""", encoding="utf-8")

    hp = ROOT / "AI_HANDOVER.md"
    if hp.exists():
        txt = hp.read_text(encoding="utf-8")
        a, b = "<!-- AUTO_STATUS -->", "<!-- /AUTO_STATUS -->"
        rows = "\n".join(
            f"| {code} | {TOKENS['channels'][code]['name_vi']} | {track(code)} | `{TOKENS['channels'][code]['dir']}` | "
            f"`{sum(1 for e in sprint_data[code]['episodes'] if is_done(e))}/{len(sprint_data[code]['episodes'])}` | `{hist_done.get(code, 0)}` |"
            for _, code in ORDERED_CHANNELS
        )
        block = (
            f"{a}\n## Live status (auto-generated by `02_HE_THONG/tools/sync_all.py` · V{VERSION} · Sprint `{sprint_window}`)\n\n"
            f"Active 2-Week Sprint: **{total_sprint_done}/{total_sprint}** (10 channels × 6 Shorts + 2 Longs) · Historical DONE before sprint: **{total_hist}**.\n\n"
            f"| Code | Channel | Track | Folder | Sprint 2W | Historical DONE |\n|---|---|---|---|---:|---:|\n{rows}\n{b}"
        )
        if a in txt and b in txt:
            txt = txt[:txt.index(a)] + block + txt[txt.index(b) + len(b):]
        else:
            txt = txt.rstrip() + "\n\n" + block + "\n"
        hp.write_text(txt, encoding="utf-8")
    print("[AI FILES] rules/READ_ME_FIRST.md · AI_HANDOVER.md status")


def _audit_docx(docx: Path, label: str, errors: list[str]):
    if not docx.exists():
        errors.append(f"{label}: missing {docx.name}")
        return
    try:
        with zipfile.ZipFile(docx) as z:
            if z.testzip() is not None:
                errors.append(f"{label}: corrupt docx {docx.name}")
            if "**" in "".join(etree.fromstring(z.read("word/document.xml")).itertext()):
                errors.append(f"{label}: raw markdown '**' in {docx.name}")
    except Exception as exc:
        errors.append(f"{label}: unreadable docx {docx.name} ({exc})")


def final_audits():
    print("\n--- FINAL V12 AUDIT (2-WEEK ROLLING SPRINT) ---")
    errors = []
    for old in ("01_KENH_DANG_LAM", "02_NGUON_AI", "04_IT_DUNG"):
        if (ROOT / old).exists():
            errors.append(f"old folder still present: {old}")
    for legacy_root in ("00_LO_TRINH_5000_VIDEO_10_KENH.docx", "00_LO_TRINH_5000_VIDEO_10_KENH.md"):
        if (ROOT / legacy_root).exists():
            errors.append(f"legacy 5000-video file still present at root: {legacy_root}")

    _audit_docx(ROOT / "00_LO_TRINH_2_TUAN_10_KENH.docx", "ROOT", errors)
    if not (ROOT / "00_LO_TRINH_2_TUAN_10_KENH.md").exists():
        errors.append("ROOT: missing 00_LO_TRINH_2_TUAN_10_KENH.md")

    for idx, code in ORDERED_CHANNELS:
        info = TOKENS["channels"][code]
        ch = ROOT / info["dir"]
        sprint_json = ROADMAP_2W / f"{idx}_{code}_2TUAN.json"
        if not sprint_json.exists():
            errors.append(f"{code}: missing {sprint_json.name}")
        lj = json.loads((ch / "LICH_NOI_DUNG.json").read_text(encoding="utf-8"))
        if not (str(lj.get("phien_ban", "")).startswith("12.") and len(lj.get("episodes", [])) == 8 and len(lj.get("shorts", [])) == 6 and len(lj.get("longs", [])) == 2):
            errors.append(f"{code}: LICH_NOI_DUNG.json counts/version wrong (expected 12.x, 8=6S+2L)")

        docx = ch / "TAI_LIEU_WORD" / f"{code}_LO_TRINH_KICH_BAN_2_TUAN.docx"
        _audit_docx(docx, code, errors)
        for extra in (ch / "TAI_LIEU_WORD").glob("*.docx"):
            if extra.name != docx.name:
                errors.append(f"{code}: stray Word file {extra.name}")

        if not (ch / f"{code}_LO_TRINH_2_TUAN.md").exists():
            errors.append(f"{code}: missing {code}_LO_TRINH_2_TUAN.md")
        if (ch / f"{code}_LO_TRINH_500.md").exists():
            errors.append(f"{code}: legacy {code}_LO_TRINH_500.md still present")

        for legacy_dir in ("KICH_BAN_V8", "KICH_BAN_V9", "KICH_BAN_V10", "SAN_PHAM"):
            if (ch / legacy_dir).exists():
                errors.append(f"{code}: legacy folder still present: {legacy_dir}")
        for f in ch.rglob("*"):
            if f.is_file() and f.stat().st_size > FAT32_LIMIT - 64 * 1024 ** 2:
                errors.append(f"{code}: file too close to FAT32 4GB limit: {f.name}")
        for name in ("GEMINI.md", "AGENTS.md", "CLAUDE.md", "NHAT_KY_KENH.md"):
            if not (ch / name).exists():
                errors.append(f"{code}: missing {name}")
        for rel_req in ("CONFIG/channel_profile.json", "CONFIG/channel_links.json", "HOC_TAP", "KICH_BAN_V12", "SAN_PHAM_DANG"):
            if not (ch / rel_req).exists():
                errors.append(f"{code}: missing V12 Channel Pod path {rel_req}")
        if not (ROOT / "04_LUU_TRU" / "HO_SO_KY_THUAT" / code).exists():
            errors.append(f"{code}: missing technical vault 04_LUU_TRU/HO_SO_KY_THUAT/{code}")

    rule_bytes = 0
    for f in [ROOT / "GEMINI.md", ROOT / "AGENTS.md"] + list((ROOT / "01_KENH").glob("*/GEMINI.md")) + list((ROOT / "01_KENH").glob("*/AGENTS.md")):
        size = f.stat().st_size
        if size > RULE_FILE_LIMIT:
            errors.append(f"Antigravity rule file over 24 KB: {f.relative_to(ROOT)} ({size} B)")
    for f in [ROOT / "GEMINI.md", ROOT / "AGENTS.md"]:
        rule_bytes += f.stat().st_size
    worst_channel = max(f.stat().st_size + (f.parent / "AGENTS.md").stat().st_size for f in (ROOT / "01_KENH").glob("*/GEMINI.md"))
    approx_tokens = (rule_bytes + worst_channel) // 3
    if approx_tokens > 20_000:
        errors.append(f"Antigravity always-on rules ≈ {approx_tokens} tokens (> 20,000 budget)")
    skills = sorted(p.parent.name for p in (ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    if len(skills) != 10:
        errors.append(f"expected 10 skills, found {len(skills)}")
    if errors:
        print("AUDIT FAILED:")
        for e in errors:
            print("  [FAIL]", e)
        sys.exit(1)
    print(f"[AUDIT PASS] 10 channels × 8 (Sprint 2 tuần) = 80 tập (60S + 20L) · 11 Word OK · FAT32 OK · 10 skills · "
          f"Antigravity always-on rules ≈ {approx_tokens:,} tokens (budget 20,000)")


def main():
    run("build_word_2tuan.py")
    sprint_data = load_sprint_roadmaps()
    hist_done = load_historical_done()
    write_owner_files(sprint_data, hist_done)
    write_ai_status(sprint_data, hist_done)
    run("sync_ai_files.py")
    if (TOOLS / "sync_to_app.py").exists():
        run("sync_to_app.py")
    final_audits()


if __name__ == "__main__":
    main()
