#!/usr/bin/env python3
"""V9.0 AI-file generator (2026-12-10). Called by sync_all.py; safe to run alone.

Writes (English, from config/design_tokens.json + config/v9_channel_identities.json):
- 01_KENH/<CODE>_<NAME>/GEMINI.md  — bespoke V9.0 channel-only rules for Antigravity
- 01_KENH/<CODE>_<NAME>/AGENTS.md  — 1-paragraph pointer
- 01_KENH/<CODE>_<NAME>/CLAUDE.md  — bespoke V9.0 channel-only rules for Claude
- .agents/skills/<slug>/SKILL.md + references/channel_dna.md — one Antigravity skill per channel
- 02_HE_THONG/claude_projects_pack/<CODE>/ — upload pack for Claude web Projects
Never deletes production content.
"""
import json
import shutil
from pathlib import Path

SYS = Path(__file__).resolve().parents[1]
ROOT = SYS.parent
TOKENS = json.loads((SYS / "config" / "design_tokens.json").read_text(encoding="utf-8"))
V9_ID = json.loads((SYS / "config" / "v9_channel_identities.json").read_text(encoding="utf-8"))["channels"]
IDX = {'KH': '01', 'LS': '02', 'SH': '03', 'LK': '04', 'TC': '05', 'TT': '06', 'SA': '07', 'TN': '08', 'QL': '09', 'MB': '10'}
SKILL = {'KH': 'kh-khoa-hoc-giai-ma', 'LK': 'lk-linh-kien-quanh-ta', 'SH': 'sh-sinh-hoc-quanh-minh', 'TC': 'tc-tien-bac-de-hieu',
         'LS': 'ls-bi-an-bon-phuong', 'TT': 'tt-the-gioi-thuat-toan', 'SA': 'sa-doc-sach-cung-minh', 'TN': 'tn-tin-ro-moi-ngay',
         'QL': 'ql-quan-ly-de-hieu', 'MB': 'mb-me-be-mac-dep'}
EXTRA = {
    'KH': 'Physics of the unbelievable, engineering disasters from sub-millimeter flaws, extreme natural limits. Separate simulation from real experiment. Never teach dangerous electrical/chemical/fire/explosion experiments.',
    'LK': 'Exact component and product model numbers, datasheets, polarity, source-ground-load. Specs only from official sources or verified measurements. Never show opening mains-powered devices, lithium batteries or microwaves.',
    'SH': 'Human body, hidden neural/immune paradoxes, extreme biology. General biology education, never medical advice or diagnosis. No gory imagery. Anatomy and scale must be correct.',
    'TC': 'Explain financial principles, hidden corporate/banking mechanics and verified math (verify calculations in code). No personal investment advice, no buy/sell calls, no price predictions, no real bank logos/UI.',
    'LS': 'After the hook attach exactly one label: Truyền thuyết / Legend · Chưa có lời giải / Unsolved · Đã được giải thích / Explained. Respect local beliefs; never promote superstition or sensationalise tragedy.',
    'TT': 'Algorithms, AI black-box mechanics, software disasters, game theory. Every algorithm visualization must run accurately in code and remain crystal-clear to non-programmers. No hacking tutorials.',
    'SA': 'Deep psychological paradoxes and applied philosophy from curated books with exact edition/author/translator/publisher. Commentary and short attributed quotes only; no pirated audiobooks/PDFs, no fake reviews. Book rights list: THU_VIEN_SACH_VA_QUYEN.json.',
    'TN': 'Global geopolitical/economic choke points & supply-chain chains with verified data and a stated cut-off date; balanced and multi-sided; never spread rumours. Event dossier template: HO_SO_SU_KIEN_MAU.json.',
    'QL': 'Workplace power psychology, negotiation subtext, and counter-intuitive business turnarounds; concrete models and scenarios; no empty slogans; not legal/HR/accounting advice.',
    'MB': 'Hidden safety science in kids clothing/footwear & optical-illusion fashion proportions for mums — strictest verification: zero health/skin/safety overclaims, never unsafe baby usage, no fear pressure on parents, true product colours.',
}


def track(code):
    return TOKENS['channels'][code].get('monetization_track', 'YPP')


def platform_line(code):
    if track(code) == 'YPP':
        return 'YouTube Partner (YPP) — publish on YouTube only (Shorts 9:16 + Long 16:9). Never mention or create assets for TikTok, Facebook, Instagram, Reels, Shopee or link-in-bio.'
    ph = TOKENS['monetization_tracks']['AFF'].get('phase', {})
    if not ph.get('links_enabled', True):
        return ('Affiliate (AFF) — CURRENT PHASE: BUILD AUDIENCE (since ' + ph.get('since', '') + '). '
                'Publish value-first videos (YouTube; TikTok/Facebook Reels allowed) with NO affiliate links, NO cart, NO shopping CTA and no disclosure line. '
                'Zero fabricated prices/reviews/tests/specs. Only the owner turns links on (design_tokens AFF.phase.links_enabled). '
                'Read `02_HE_THONG/rules/AFFILIATE_HANDBOOK.md` §0.')
    return ('Affiliate (AFF) — YouTube (links in description), TikTok/TikTok Shop, Shopee Video/Shopee Affiliate, Facebook Reels. '
            'Mandatory disclosure, zero fabricated prices/reviews/tests/specs/links, owner product brief `SAN_PHAM_BRIEF.json`, '
            'rights-cleared real product media allowed (log in `NGUON_ANH_SAN_PHAM.md`). Read `02_HE_THONG/rules/AFFILIATE_HANDBOOK.md`.')


def aff_step(code):
    if track(code) != 'AFF':
        return ''
    if not TOKENS['monetization_tracks']['AFF'].get('phase', {}).get('links_enabled', True):
        return ' BUILD-AUDIENCE phase: value-first with zero links, zero cart, zero disclosure (AFFILIATE_HANDBOOK §0).'
    return ' Check for `SAN_PHAM_BRIEF.json`; if a specific product is needed and missing, ask once.'


def jenny_meme_tier_line(code):
    if code in ('LS', 'SA', 'TN'):
        return (
            '**Tier B — V11.0 Dry-Wit Editorial & Visual Continuity (`V10_CAPCUT_DIRECTOR_PLAYBOOK.md` §1.5–1.6):** '
            'Use `capcut_fx_engine_v10.js` V11.0 (`txZoomThrough`, `txWhipPanMotionBlur`, `txXRayPeelReveal`, `applyChannelColorGrade`), rotate 6 Edit Archetypes, pick channel-exclusive stickers (`stickers_v11/{code}/`) + 3D Fluent Emojis (`emoji_3d/`, `drawEmoji3DPop`) + `≥1–2` ironic Side-Notes + `≥2` doodles (NEVER joke on tragedy!). Enforce 3-episode anti-repeat cooldown via `asset_cooldown_v11.py`!'
        ).replace('{code}', code)
    return (
        f'**Tier A — V11.0 Seamless Continuity × 6 Rotating Edit Archetypes × 180+ Anti-Repeat 3D Emoji/Sticker/Meme Pool (`V10_CAPCUT_DIRECTOR_PLAYBOOK.md` §1.5–1.6):** '
        f'NEVER repeat the same 9-beat edit formula or old 8 flat SVGs! Use `capcut_fx_engine_v10.js` V11.0 (`txZoomThrough`, `txWhipPanMotionBlur`, `txXRayPeelReveal`, `txTactileSlidePush`, `applyChannelColorGrade`, `drawTextBehindSubject`), channel-exclusive vinyl stickers (`stickers_v11/{code}/`), glossy 3D Fluent Emojis (`emoji_3d/`, `drawEmoji3DPop`), context-matched Reaction Memes, & keyword-timed Side-Notes. MUST pass `asset_cooldown_v11.py --check` (0 repeated meme/sticker within 3 episodes & 0 consecutive archetype repeat)!'
    )


def dna_block(code, info):
    v9 = V9_ID[code]
    cs = v9['color_system']
    vp = v9['voice_profile']
    local = []
    ch = ROOT / info['dir']
    for f in ('NGUON_RIENG_KENH.md', 'THU_VIEN_SACH_VA_QUYEN.json', 'HO_SO_SU_KIEN_MAU.json'):
        if (ch / f).exists():
            local.append(f'`{f}`')
    return f"""- **Names:** {info['name_vi']} / {info['name_en']} · slogan `{info['slogan_vi']}` / `{info['slogan_en']}`
- **Track:** {platform_line(code)}
- **V9.6 Vietnam-First Viral Positioning (`30 Viral VN Kill-Shot/channel`):** {v9['content_positioning']}
- **V10.5 Jenny Huỳnh Sạch × Meme Duyên Mandate (`capcut_fx_engine_v10.js` V10.5 + `02_HE_THONG/meme_library/`):** {jenny_meme_tier_line(code)} Plan `Side-Note` + `Meme/Reaction` columns right in Đợt 1/5 script!
- **V10.6 Studio-Grade Photorealistic Coded Models & Tri-Layer Hybrid Mandate (`~55–60%` Real Footage + `~35–40%` Photoreal Non-AI Coded Models + Zero-Jitter Clean Editing):** Weave non-repeating real 1080p/4K clips & 2K–5K photos (`Short: ≥6–8 clips + 3–5 photos` · `Long: ≥40–55 clips + 15–20 photos`, **cap `≤2` uses/asset, 0 repeated clip timestamps!**) with **studio-grade 24fps sub-pixel HTML5 Canvas 2D / SVG / WebGL animated explanatory models** (`≥2–3`/Short · `≥8–12`/Long): **{v9.get('v10_3_coded_explainer_model', 'Animated structural cross-sections & step-by-step visual models')}**. **V10.6 HARD BAN ON CRUDE "MS PAINT" PRIMITIVES (`V10_3_HYBRID_EXPLAINER_STANDARD.md` §0.5):** NEVER ship lazy 15-line flat rectangles, boxy cartoon polygons, 3 flat concentric ovals for fire, or sparse uniform dots! Leverage full engineering craft (**150–300+ lines/model · Real-Photo Cutaway / Photoreal Studio Plate compositing + PBR-style brushed metal/bolts/flanges/specular highlights/grounded shadows + translucent liquid meniscus/ripples + turbulent volumetric fire/smoke/mist physics + machined analog gauges**, *Animagraffs × Veritasium × Vox × Branch Education*). **V10.4 HARD BAN ON "AI THEMES":** NEVER use dark-navy glowing blueprint grids (`#09101E`), neon UI outlines, dark rounded UI cards (`01/02/03`), or bright-video → dark-code luminance clashes; 100% lighting sync + `0.22s xfade`. Also **HARD BAN:** FFmpeg `zoompan` pixel jitter, integer `overlay` wobble, crooked `rotate` frames, messy cutouts, and ugly AI web-UI HUD pills!
- **V12.0 Balanced 5-Stage Equal Engine (`20%/stage` · Shorts & Long — NEVER merge stages!):** Đợt 1/5 (20%: Competitor Benchmark + Primary-URL Fact-Check + V3 Retention Script via `CONFIG/content_playbook_v3.md` & `script_retention_lint_v3.py` + Rotate 1/6 Edit Archetype via `asset_cooldown_v11.py --suggest` + 7-Column V3 Storyboard) → Đợt 2/5 (20%: Vietnam-First Anti-Repetition HD Media + `rembg` Hero Cutouts + `asset_cooldown_v11.py --check` + `media_curator_v10.py` + Copyright Shield) → Đợt 3/5 (20%: Single-Model Natural `1.00×` Expressive Voice + 3-Layer Soundscape via `soundscape_mixer_v3.py` + `word_aligner_v12.py` + 1-Line Subtitles + 100% Ear Audit) → Đợt 4/5 (20%: Channel-Family SDK Photoreal X-Ray Models via `sdk_channels_v12.js`/`geo_map_v12.js` + `capcut_fx_engine_v10.js` V3 Continuity/Deadpan/Typography + 2-Round Visual QA strict market calibration `≥ 8.5/10`) → Đợt 5/5 (20%: Parallel 30fps Full-HD MP4 via `render_parallel_v12.mjs` + MP4 Audio/8-Frame Audit + 100% Real-Photo Thumbnail `9:16`/`16:9` + Full V12 `qa_check.py` + `asset_cooldown_v11.py --record` + Clean 3-File Output & Vault via `package_delivery_v12.py` + `self_learning_engine.py --record-episode` (`≥ 3` real flaws) + `sync_all.py`).
- **V9.6 Bespoke Studio Identity (ZERO AI UI Widgets / ZERO Copy-Paste):** **{v9['studio_identity']}** — {v9['visual_grammar']}
- **V9.6 Jenny Huỳnh × Master CapCut Editing DNA:** {v9.get('capcut_jenny_huynh_dna', '')}
- **V9.6 ELI5 First-Listen Clarity Rule:** {v9.get('v10_eli5_analogy_rule', '')}
- **V9.6 Signature Visual Gimmick:** {v9['signature_visual_gimmick']}
- **V9.6 Bespoke Art Lock (`art_studio_v8.py --channel {code} --preset editorial_plate`):** `{v9['art_prompt_lock']}` *(Negative: `{v9['art_negative_lock']}`)*
- **V10.4 Color System:** bg `{cs['bg']}`{f" · coded-model daylight `{cs['coded_model_bg_daylight']}`" if cs.get('coded_model_bg_daylight') else ''} · surface `{cs['surface']}` · ink `{cs['ink']}` · primary `{cs['primary']}` · accent `{cs['accent']}`
- **V10.2 Viral Competitor Benchmark Mandate (Đợt 1/5 · BOTH Shorts & Long):** Before locking script, voice speed, or edit plan, research **2–3 hot Vietnamese YouTube videos** on the exact topic/niche (*CDTeam*, *Kiến Thức Thú Vị*, etc.) — learn their strengths (hook, vocal energy/speed, pacing) and outperform their weaknesses; record in `nguon_claim.md`.
- **V10.2 Expressive Natural-Speed Human Storyteller Voice (`voiceover_studio_v9.py --channel {code} --mode paragraph` + `capcut_sfx_studio.py`):** {v9['narrator_persona']} *(Primary `{vp['primary_engine']}` (`gemini-3.1-flash-tts-preview` `{vp['gemini_voice']}`) · Fallback `VieNeu ⭐ {vp['vieneu_preset']}` at `1.00×` · **HARD BAN `atempo < 0.95`** · Shorts `4.10–4.75 w/s` (`0.16–0.28s` pauses) / Long `4.00–4.65 w/s` (`0.28–0.45s` pauses, `2,650–3,000` words for `10–12 min` — NEVER slow audio to stretch duration!) · `bgm_cuts` on twists · `-14 LUFS`, NO `aecho` · Mandatory 0:00→end Full-Audio 5-Point Audit in `audio_audit_v95.md`)*
- **V9.6 Compact YouTube-Clean Subtitles:** `BeVietnamPro-SemiBold` (`36–40px` Short), crisp white text + soft shadow/outline OR minimal `rgba(0,0,0,0.52)` strip — **ZERO bordered boxes, ZERO glow frames, ZERO stacked topic pill badges!**
- **V9.6 Viral CTR Thumbnail Archetype (NO outer border frame / NO CSS gauge boxes / NO AI gibberish!):** {v9['thumbnail_archetype']}
- **Fonts:** heading `{info['fonts']['heading']}` · subtitles `{info['fonts']['body']}` (in `02_HE_THONG/fonts/`)
- **Outro (`OUTRO_NO_LOGO`):** Sharp payoff + natural debate question (Shorts) or Binge-Session bridge to next Long video. Zero channel logo.
- **Channel rules:** {EXTRA[code]}
- **Channel-only sources:** {', '.join(local) if local else 'none'}"""


def ensure_lessons_file(code, info):
    """Initialize a persistent per-channel Viewer-POV self-learning playbook if missing (NEVER overwrites)."""
    ch = ROOT / info['dir']
    p = ch / 'BAI_HOC_KENH.md'
    if p.exists():
        return p
    v9 = V9_ID[code]
    starter = f"""# BÀI HỌC CHAO CHUỐT & DẤU ẤN KÊNH — {code} · {info['name_vi']}

> **Tự học sau mỗi video (Chủ kênh chốt 2026-12-13):** Sau mỗi tập hoàn thành, AI bắt buộc đóng vai **người xem YouTube thật lần đầu bấm vào video** để tự phê bình thẳng thắn, rút bài học cụ thể về cách thể hiện dấu ấn riêng của kênh `{code}` (**{v9['studio_identity']}**), cập nhật gọn mục `## 1.` bên dưới (tối đa 6–10 gạch đầu dòng tinh lọc) và chạy `sync_all.py` để tự nạp vào `GEMINI.md` / `CLAUDE.md` / `SKILL.md` của kênh `{code}`.

## 1. Quy tắc chao chuốt đang áp dụng (Tự nạp vào chỉ dẫn AI kênh {code})
- **Giữ chặt dấu ấn độc bản `{code}`:** Mọi khung hình, nhịp cắt CapCut và chất giọng phải làm nổi bật thế giới **{v9['studio_identity']}** (không lẫn sang 9 kênh còn lại, 0 thẻ UI AI).
- **Nhịp thị giác sống động:** Với các câu > 3,5 giây (Short) hoặc > 5 giây (Long), luôn có ≥2 góc máy/bố cục cắt rõ rệt hoặc kết hợp video clip thực tế CC0 + Foley thu thật để người xem không thấy "ảnh tĩnh".
- **Khớp 100% giữa tai nghe và mắt thấy:** Con số, thuật ngữ, cảm xúc bối cảnh ảnh/clip phải khớp tuyệt đối với câu thoại đang đọc.

---

## 2. Nhật ký tự đánh giá đóng vai người xem sau từng tập (Viewer-POV Critique Log)

*(Chưa có bản đánh giá tập V9.6 đầu tiên — AI sẽ tự điền ngay sau khi hoàn tất tập V9.6 tiếp theo của kênh `{code}`.)*
"""
    p.write_text(starter, encoding='utf-8')
    return p


def load_active_lessons(code, info):
    """Read compact V3 self-learning memory from HOC_TAP/ACTIVE_LESSONS.md (fallback to BAI_HOC_KENH.md Sec 1)."""
    ch = ROOT / info['dir']
    active_p = ch / 'HOC_TAP' / 'ACTIVE_LESSONS.md'
    if active_p.exists():
        lines = active_p.read_text(encoding='utf-8').splitlines()
        bullets = [ln.strip() for ln in lines if ln.strip().startswith('- ')]
        if bullets:
            out = '\n'.join(bullets[:10])
            if len(out) > 3600:
                out = out[:3580].rsplit('\n', 1)[0] + '\n- *(Full memory in `HOC_TAP/learning_db.json`)*'
            return out

    p = ensure_lessons_file(code, info)
    txt = p.read_text(encoding='utf-8')
    lines = txt.splitlines()
    bullets = []
    in_sec1 = False
    for ln in lines:
        s = ln.strip()
        if s.startswith('## 1.'):
            in_sec1 = True
            continue
        if in_sec1 and (s.startswith('## ') or s == '---'):
            break
        if in_sec1 and s.startswith('- '):
            bullets.append(s)
            if len(bullets) >= 12:
                break
    if not bullets:
        return '- (Read `BAI_HOC_KENH.md` for latest Viewer-POV craft lessons.)'
    out = '\n'.join(bullets)
    if len(out) > 4200:
        out = out[:4180].rsplit('\n', 1)[0] + '\n- *(Full log in `BAI_HOC_KENH.md`)*'
    return out


def gemini(code, info):
    lessons = load_active_lessons(code, info)
    return f"""# {code} · {info['name_vi']} — bespoke V12.0 studio rules for Antigravity (2026-12-17)

Commands in this folder default to channel `{code}`. Read **`02_HE_THONG/rules/V12_MASTER_CONSTITUTION.md`** (Single Source of Truth — overrides all legacy V5–V11 conflicts!) together with root `GEMINI.md`; this file locks `{code}`'s completely independent visual, edit-continuity, photoreal coded-model, vocal, and thumbnail identity across all 10 parallel channels.

## V12.0 Bespoke Studio DNA
{dna_block(code, info)}

## Evolved Channel Craft Rules (Auto-Synced from `BAI_HOC_KENH.md` — Strict Market-Calibrated Self-Learning)
{lessons}

## Paths for this channel (Standalone Channel Pod — safe for 10 parallel chat sessions!)
- **How to run solo:** The owner can attach ONLY this folder (`{info['dir']}/`) to a chat session! Read `CONFIG/channel_profile.json`, `CONFIG/channel_links.json`, `CONFIG/content_playbook_v3.md` (bespoke Hook/Sawtooth/Ending playbook), `HOC_TAP/` (`ACTIVE_LESSONS.md`, `yt_crawl_report.md`), `BAI_HOC_KENH.md`, `LICH_NOI_DUNG.json`, and last 20 lines of `NHAT_KY_KENH.md`. Shared read-only engine lives at `../../02_HE_THONG/`.
- **Single Source of Truth:** `../../02_HE_THONG/rules/V12_MASTER_CONSTITUTION.md` + `../../02_HE_THONG/rules/V3_CONTENT_RETENTION_PLAYBOOK.md` + `../../02_HE_THONG/rules/OWNER_RULES.md`.
- **Clean 3-File Upload Output (Owner deletes freely after posting!):** Run `python3 ../../02_HE_THONG/tools/package_delivery_v12.py --channel {code} --episode <EP> --format <short|long> --video ... --thumbnail ... --seo ... --work-dir ...` → outputs **ONLY 3 files** (`video.mp4`, `thumbnail.png`, `noi_dung_dang.txt`) into `SAN_PHAM_DANG/<EP>/` AND safely archives all copyright/technical evidence (`LICENSES_CREDITS.md`, `nguon_claim.md`, SRTs, audio audit) into `../../04_LUU_TRU/HO_SO_KY_THUAT/{code}/<EP>_hoso.zip`!
- **Per-Channel Lock-Safe State:** Cooldown state is isolated at `../../02_HE_THONG/state_per_channel/cooldown_{code}.json` (0 race conditions across parallel sessions).
- **V12.0 Mandatory Tools:** `yt_channel_crawler.py`, `self_learning_engine.py`, `script_retention_lint_v3.py`, `soundscape_mixer_v3.py`, `qa_check.py`, `word_aligner_v12.py`, `asset_dam_v12.py`, `asset_cooldown_v11.py`, `render_parallel_v12.mjs`, `package_delivery_v12.py`, `sync_to_app.py`, `voiceover_studio_v9.py`, `stock_hunter_v10.py --vietnam-first`, `copyright_audit_v10.py`.
- **Auto-Sync to Owner's App (Standing Order — Do Not Ask!):** Whenever any YouTube episode, roadmap, schedule, or link changes, ALWAYS run `python3 ../../02_HE_THONG/tools/sync_all.py` (which auto-runs `sync_to_app.py` → mirrors updated data & calendar into `/home/nguyendat/projects/find_product_china-ytb9/data/youtube-roadmap/`).
- **V12.0 Scripts Folder:** `KICH_BAN_V12/<EP>_V12/` (unified across all 10 channels). Active 2-Week Sprint master: `../../02_HE_THONG/roadmap_2tuan/{IDX[code]}_{code}_2TUAN.json` + `{code}_LO_TRINH_2_TUAN.md`.
"""


def agents(code, info):
    v9 = V9_ID[code]
    return (f"# {code} · {info['name_vi']} ({info['name_en']}) — V12.0 Studio: {v9['studio_identity']}\n\n"
            f"Channel folder for `{code}` (track {track(code)} · V12.0 Single-Source Constitution × 10 Parallel Independent Studios × YPP 2026 Auto-QA Shield + Viewer-POV Self-Learning in `BAI_HOC_KENH.md`). "
            f"Antigravity: follow `GEMINI.md` here + root `GEMINI.md` + `02_HE_THONG/rules/V12_MASTER_CONSTITUTION.md`. Claude: follow `CLAUDE.md` here + root `CLAUDE.md`. "
            f"Never mix visual style, components, voices, schedules, or logs with other channels.\n")


def claude(code, info):
    lessons = load_active_lessons(code, info)
    return f"""# {code} · {info['name_vi']} — bespoke V12.0 studio rules for Claude (2026-12-17)

Commands in this folder default to channel `{code}`. Follow **`02_HE_THONG/rules/V12_MASTER_CONSTITUTION.md`** (Single Source of Truth) + root `CLAUDE.md`; this file locks `{code}`'s independent visual, continuity, photoreal coded-model, editing, and vocal studio identity. Talk to the owner in Vietnamese.

## V12.0 Bespoke Studio DNA
{dna_block(code, info)}

## Evolved Channel Craft Rules (Auto-Synced from `BAI_HOC_KENH.md` — Strict Market-Calibrated Self-Learning)
{lessons}

## Paths for this channel (Standalone Channel Pod)
- **Standalone Mode:** Attach ONLY `{info['dir']}/` to run parallel sessions! Local config: `CONFIG/channel_profile.json`, `CONFIG/channel_links.json`, `CONFIG/content_playbook_v3.md`, `HOC_TAP/` (`ACTIVE_LESSONS.md`, `yt_crawl_report.md`), `BAI_HOC_KENH.md`, `NHAT_KY_KENH.md`.
- **Single Source of Truth:** `../../02_HE_THONG/rules/V12_MASTER_CONSTITUTION.md` + `../../02_HE_THONG/rules/V3_CONTENT_RETENTION_PLAYBOOK.md` + `../../02_HE_THONG/rules/OWNER_RULES.md`.
- **Clean 3-File Upload Output:** Use `package_delivery_v12.py` -> outputs **ONLY 3 files** (`video.mp4`, `thumbnail.png`, `noi_dung_dang.txt`) into `SAN_PHAM_DANG/<EP>/` + archives copyright/technical evidence into `../../04_LUU_TRU/HO_SO_KY_THUAT/{code}/<EP>_hoso.zip`.
- **V12/V3 Mandatory Tools:** `yt_channel_crawler.py`, `self_learning_engine.py`, `script_retention_lint_v3.py`, `soundscape_mixer_v3.py`, `qa_check.py`, `word_aligner_v12.py`, `asset_dam_v12.py`, `asset_cooldown_v11.py`, `render_parallel_v12.mjs`, `package_delivery_v12.py`, `sync_to_app.py`, `copyright_audit_v10.py`.
- **Auto-Sync to Owner's App (Do Not Ask!):** After any YouTube episode/roadmap/schedule change, run `python3 ../../02_HE_THONG/tools/sync_all.py` (auto-syncs to `/home/nguyendat/projects/find_product_china-ytb9/data/youtube-roadmap/`).
- **V12.0 Scripts Folder:** `KICH_BAN_V12/<EP>_V12/` · Active 2-Week Sprint master: `../../02_HE_THONG/roadmap_2tuan/{IDX[code]}_{code}_2TUAN.json` + `{code}_LO_TRINH_2_TUAN.md`.
"""


def skill(code, info):
    v9 = V9_ID[code]
    return f"""---
name: {SKILL[code]}
description: >-
  Use this skill when the owner asks to script, produce, fix, preview or plan V12.0 bespoke studio videos ({v9['studio_identity']} · Single-Source Constitution × YPP 2026 Auto-QA Shield × Photoreal X-Ray Coded Models) for {info['name_vi']}
  ({code}, track {track(code)}) — e.g. "tập ... kênh {code}", "kịch bản kênh {code}", "tiến hành kênh {code}".
---

# {code} · {info['name_vi']} — V12.0 Bespoke Hybrid Explainer Studio Skill ({v9['studio_identity']})

1. Load context: **`02_HE_THONG/rules/V12_MASTER_CONSTITUTION.md`** (PRIMARY — overrides any legacy V5–V11 conflicts!), root `GEMINI.md`, `{info['dir']}/GEMINI.md`, `{info['dir']}/BAI_HOC_KENH.md`, `02_HE_THONG/rules/OWNER_RULES.md`, `02_HE_THONG/config/v9_channel_identities.json`, `02_HE_THONG/config/audio_mood_catalog.json`{', `02_HE_THONG/rules/AFFILIATE_HANDBOOK.md`' if track(code) == 'AFF' else ''}. Deep references: `V10_3_HYBRID_EXPLAINER_STANDARD.md`, `V10_CAPCUT_DIRECTOR_PLAYBOOK.md`, [references/channel_dna.md](references/channel_dna.md).
2. Read the active **2-Week Rolling Sprint** (`02_HE_THONG/roadmap_2tuan/{IDX[code]}_{code}_2TUAN.json` & `{info['dir']}/{code}_LO_TRINH_2_TUAN.md`) + last 20 lines of `{info['dir']}/NHAT_KY_KENH.md`.{aff_step(code)} Lock Packaging (Rarity + 3 Curiosity-Gap Titles `≤ 58 chars` + 100% Real-Photo Thumbnail: `{v9['thumbnail_archetype']}`) BEFORE writing any script.
3. Execute strictly across **5 TRULY EQUAL-LOAD stages (`20% / 20% / 20% / 20% / 20%`)** — NEVER merge stages; stop cleanly at the end of EVERY stage for owner `"tiếp"`:
   - **Đợt 1/5 (20%) — Real Competitor Benchmark, Primary-URL Fact-Check, V3 Retention Script & Edit-Archetype Blueprint:** Read `{info['dir']}/CONFIG/content_playbook_v3.md` + `HOC_TAP/ACTIVE_LESSONS.md`. Log **`≥ 2` real primary source URLs (`https://...`)** + real competitor video benchmarks in `nguon_claim.md` (checked by `qa_check.py --claims`). Run `asset_cooldown_v11.py --suggest --channel {code} --tags <topic>` to pick a fresh rotating Edit Archetype (#1–#6). Write 100% spoken Vietnamese script with 3-Layer 2.5s Hook + Sawtooth Tension–Release (`Short 48–58s · 205–238w` rotating **Seamless Loop / Identity Split / Cliffhanger→Long / Mic-Drop**; `Long 2,650–3,000w` with 4 Re-Hooks), pass `script_retention_lint_v3.py` (`0 FAIL`), and output 7-column V3 Director Storyboard (`storyboard_vi.md`).
   - **Đợt 2/5 (20%) — Vietnam-First Anti-Repetition HD Media, Hero Cutouts, Cooldown Lock & Copyright Shield:** Curate distinct 1080p/4K clips & 2K–5K photos (filter out Western/Dubai mismatches on VN topics; cap `≤ 2` uses/asset, 0 repeated clip timestamps) + `rembg` hero cutouts. Pass `media_curator_v10.py --storyboard` (`0 FAIL`) + `asset_cooldown_v11.py --check` (`0 FAIL`) + `copyright_audit_v10.py` (`0 FAIL`) + 100% `read_file` check.
   - **Đợt 3/5 (20%) — Single-Model `1.00×` Expressive Voice + Genre-Matched Clean Audio:** Select genre-matched free instrumental BGM (no slapstick chase music under serious topics, no pumping sidechain) + real PD/CC0 Foley. Synthesize **100% of the episode on ONE single model** (`gemini-3.1-flash-tts-preview --mode paragraph`, NEVER mix `3.1` and `2.5`; `VieNeu T=0.52 1.00×` full-episode fallback only; **HARD BAN `atempo < 0.95`**), `-14.0 LUFS`, 1-line Short `phu_de_vi.srt` / Soft CC Long, **100% Ear Audit (`read_file`)**, and `qa_check.py --audio-timing --srt --tts-srt` (`0 FAIL`).
   - **Đợt 4/5 (20%) — Channel-Matched Photoreal Coded Models + Continuity Edit & 2-Round Visual QA:** Code photoreal models strictly within `{code}`'s visual ecosystem (NO cross-channel gauges, NO dark-navy AI themes `#0D1B2A`, NO top-center HUD Pill badges `• ...`, NO MS Paint primitives, NO mismatched animated numbers!) + smooth transitions (`capcut_fx_engine_v10.js`). Run 2-round `read_file` Visual QA across ALL models & key shots (strict market standard `≥ 8.5/10`).
   - **Đợt 5/5 (20%) — Final Full-HD MP4, Real-Photo Thumbnail (`9:16` Short / `16:9` Long · `≤ 2MB`), Full V12 Auto-QA & Self-Learning:** Render Full-HD MP4 (`ffprobe` + `ebur128` + **100% MP4 audio ear audit** + 8 decoded frames via `read_file`) + 100% Real-Photo Thumbnail (`1080×1920` Short / `1280×720` Long, `≤ 2MB`) + `noi_dung_dang_vi.txt` + **full V12 `qa_check.py` (`--srt --tts-srt --seo --audio-timing --copyright --media-dir --thumbnail --claims --video`, `0 FAIL`)** + `asset_cooldown_v11.py --record` + ZIP `< 4 GB` (`CRC=PASS`), clean `/tmp/`, update `NHAT_KY_KENH.md` + roadmap.
   - **Mandatory Honest Post-Episode Viewer-POV Self-Review (end of Đợt 5/5):** Critique objectively on strict YouTube market calibration (`8.0` publishable · `8.5` strong · `9.0+` rare — STOP fake `9.8/10`!), record **`≥ 3` real flaws** via `python3 02_HE_THONG/tools/self_learning_engine.py --channel {code} --record-episode <EP> --score <S> --flaw "cat|title|rule|sev" ...`, log full critique in `{info['dir']}/BAI_HOC_KENH.md`, then run `python3 02_HE_THONG/tools/sync_all.py` (`[AUDIT PASS]`).
4. Report to the owner in Vietnamese with `HOAN_THANH` / `MOT_PHAN` / `CHUA_LAM` / `CHUA_KIEM` + the honest Viewer-POV self-review & newly recorded channel lessons.
"""


def skill_ref(code, info):
    lessons = load_active_lessons(code, info)
    return f"# {code} · {info['name_vi']} — V12.0 Bespoke Hybrid Explainer Studio DNA (reference)\n\n{dna_block(code, info)}\n\n## Evolved Channel Craft Rules (`BAI_HOC_KENH.md`)\n{lessons}\n"


PACK_RULES = ['V12_MASTER_CONSTITUTION.md', 'V3_CONTENT_RETENTION_PLAYBOOK.md', 'OWNER_RULES.md', 'V10_3_HYBRID_EXPLAINER_STANDARD.md', 'V10_CAPCUT_DIRECTOR_PLAYBOOK.md', 'V9_YOUTUBE_PSYCHOLOGY_STANDARD.md', 'MASTER_STANDARD.md', 'CLAUDE_PROMPT_KIT.md']


def main():
    for code, info in TOKENS['channels'].items():
        ch = ROOT / info['dir']
        (ch / 'GEMINI.md').write_text(gemini(code, info), encoding='utf-8')
        (ch / 'AGENTS.md').write_text(agents(code, info), encoding='utf-8')
        (ch / 'CLAUDE.md').write_text(claude(code, info), encoding='utf-8')

        sk = ROOT / '.agents' / 'skills' / SKILL[code]
        (sk / 'references').mkdir(parents=True, exist_ok=True)
        (sk / 'SKILL.md').write_text(skill(code, info), encoding='utf-8')
        (sk / 'references' / 'channel_dna.md').write_text(skill_ref(code, info), encoding='utf-8')

        pack = SYS / 'claude_projects_pack' / code
        if pack.exists():
            shutil.rmtree(pack)
        pack.mkdir(parents=True)
        root_claude = (ROOT / 'CLAUDE.md').read_text(encoding='utf-8')
        (pack / 'CLAUDE.md').write_text(root_claude + '\n\n---\n\n' + claude(code, info), encoding='utf-8')
        for f in PACK_RULES + (['AFFILIATE_HANDBOOK.md'] if track(code) == 'AFF' else []):
            shutil.copy2(SYS / 'rules' / f, pack / f)
        shutil.copy2(SYS / 'config' / 'design_tokens.json', pack / 'design_tokens.json')
        shutil.copy2(SYS / 'config' / 'v9_channel_identities.json', pack / 'v9_channel_identities.json')
        shutil.copy2(SYS / 'config' / 'audio_mood_catalog.json', pack / 'audio_mood_catalog.json')
        shutil.copy2(SYS / 'config' / 'pronunciation_dict.json', pack / 'pronunciation_dict.json')
        pb3 = ch / 'CONFIG' / 'content_playbook_v3.md'
        if pb3.exists():
            shutil.copy2(pb3, pack / 'content_playbook_v3.md')
        rm_2w_md = ch / f'{code}_LO_TRINH_2_TUAN.md'
        if rm_2w_md.exists():
            shutil.copy2(rm_2w_md, pack / f'{code}_LO_TRINH_2_TUAN.md')
        rm_2w_json = SYS / 'roadmap_2tuan' / f'{IDX[code]}_{code}_2TUAN.json'
        if rm_2w_json.exists():
            shutil.copy2(rm_2w_json, pack / f'{IDX[code]}_{code}_2TUAN.json')
        print(f'[AI FILES V12.0] {code} ({track(code)}) -> {V9_ID[code]["studio_identity"]}')


if __name__ == '__main__':
    main()
