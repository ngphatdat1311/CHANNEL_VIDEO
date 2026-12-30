# MASTER STANDARD — VIDEO PRODUCTION SYSTEM (V8.4 · 2026-12-07 · GOLD MASTER)

> **V8.4 Priority Notice (Locked 2026-12-07):** [`V8_ANIMATED_STORY_STANDARD.md`](V8_ANIMATED_STORY_STANDARD.md) is the active V8.4 specification (Real-World Hybrid 2.5D animated character storytelling kiểu *Quà Tặng Cuộc Sống* × verified CC0/CC-BY HD real photography/footage + hot trends, **100% untouched original hand-painted character faces / NO mouth animation**, calm motion & `0.38s` crossfades, High-Energy Brisk Single-Speaker Gemini TTS `72–85s` + 3-layer audio baked into MP4, **5-Stage Per-Video Anti-Overload pipeline**, Rolling 5-Video Script Packs `4 Shorts + 1 Long`, VI-first). Where V8.4 differs from earlier V7.0 clauses below (no characters/mascot, no `<img>` inside video, SFX-only silent MP4, simultaneous VI+EN), **V8.4 wins**. Safe zones, subtitle rules, `OUTRO_NO_LOGO`, Soft CC for Long, honesty rules, track separation (YPP vs AFF BUILD-AUDIENCE), and ZIP-only < 4 GB FAT32 remain **100% enforced**.
> **Read first:** [`V8_ANIMATED_STORY_STANDARD.md`](V8_ANIMATED_STORY_STANDARD.md), then [`OWNER_RULES.md`](OWNER_RULES.md).
> **Affiliate channels (`MB`, `LK`, `SA`) also read:** [`AFFILIATE_HANDBOOK.md`](AFFILIATE_HANDBOOK.md) — it overrides this file where they conflict.

**Scope:** all 10 channels, 500 videos each (450 Shorts 9:16 + 50 Long 16:9) = 5,000 videos.
**Production AIs:** Claude and Antigravity — two independent full-stack producers (A→Z). The owner rotates them by quota (e.g. Claude episodes 1–5, Antigravity 6–10). Both read and write the same `NHAT_KY_KENH.md`. Never push work to the other AI.

**Priority rule:** this standard overrides every conflicting rule in older V3.x / V4.x / V5.0 documents (multi-platform plans for YPP channels, hybrid AI images inside the video, silent outros, logos on the outro, single-title output, separate `HASHTAGS:` sections, presenters/mascots). It keeps the good core of V4.0 (source/claim verification), V4.1 (realistic SFX/ambience, no AI voice and no music inside the delivered MP4) and V4.2 (true stories ranked A/B/C first, no inserted real-world footage on YPP channels).

**Superseded in V6.x (do not follow even if older copies say so):** "Hybrid Visual Engine — AI images + code motion" (V5.0/V5.1), "4–6 AI images per Short / 14–20 per Long", "Python/PIL motion", "Shorts 35–58 s", "Wave 1 only KH & LS". Current rules: 100% code living world at 24 fps, Shorts 70–75 s, all 10 channels active.

---

## 1. MONETIZATION TRACKS & PLATFORM POLICY

| Track | Channels | Platforms | Formats |
|---|---|---|---|
| **YouTube Partner (`YPP`)** | `KH`, `LS`, `SH`, `TC`, `TT`, `TN`, `QL` | **YouTube only** | YouTube Long 16:9 (1920×1080, 10–18 min) + YouTube Shorts 9:16 (1080×1920, 70–75 s) |
| **Affiliate (`AFF`)** | `MB`, `LK`, `SA` | YouTube (links in description) · TikTok / TikTok Shop · Shopee Video / Shopee Affiliate · Facebook Reels | One 9:16 master per language reused on all short-form platforms + YouTube Long 16:9 buying guides |

- **YPP channels:** never plan, write CTAs, appendices or assets for TikTok, Facebook, Instagram, Reels, Threads, Shopee, link-in-bio pages or any platform other than YouTube. `qa_check.py` blocks these mentions for YPP channels.
- **AFF channels:** multi-platform publishing is allowed; per-platform publishing text, affiliate disclosure and link rules are defined in `AFFILIATE_HANDBOOK.md`. Instagram, Threads and link-in-bio pages are still out of scope unless the owner adds them.
- Never publish anything yourself on any platform.

---

## 2. LONG VIDEOS (EVERGREEN, INDEPENDENT) & THE EN MARKET (ZERO-TRANSLATION)

### 2.1 No compilation or stitched-Shorts long videos
- Never stitch Shorts into a Long; never stretch a question answerable in 45 s into 10 minutes; never make loose "Top 5 stories…" listicles.
- **Long-Worthy Gate:** a Long topic is independent of the Shorts schedule and has at least **three layers of explanation**:
  1. *Surface / strong curiosity paradox* (cold open 0:00–0:45)
  2. *Multi-variable internal mechanism* (3 main chapters with a mini-hook / pattern interrupt every 90–120 s; 60–90 s is better)
  3. *Twist / real-world consequence that changes the viewpoint* (acts IV–V)
- **Four-phase workflow for Long videos:**
  - **Phase 1 — concept & blueprint:** lock **3 A/B thumbnail concepts** (`thumb_A`, `thumb_B`, `thumb_C`, ≤ 3 words each, clearly different angle/layout, for YouTube Studio *Test & Compare*), 5 titles with 1 pre-selected best, 5-act outline, fact/source table.
  - **Phase 2 — script per act & 2 SRT layers:** 300–450 words per act with an emotional wave; lock the outro line; export `phu_de_*.srt` (uploaded as **Soft CC**) + `CAPCUT/tts_*.srt` (100% phonetic for the voice tool); export `HANDOFF_BRIEF.json` only if the owner asks to split phases.
  - **Phase 3 — storyboard, code, preview, final render:** per-scene storyboard → code each act as a 100% code living world → low-cost preview → inspect → fix → final render (`act_01.mp4` … `act_05.mp4`, `outro.mp4`, **no burned-in subtitles on 16:9**, only animated labels/callouts) → concat with FFmpeg → 3 A/B thumbnails (`1280×720`) for VI and EN, checked at `168×94 px`.
  - **Phase 4 — SFX, outro, QA, packaging:** SFX V4.1, `tts_normalize.py`, `qa_check.py` 0 FAIL, honest visual QA of contact sheet + 3 thumbnails, ZIP-only.
- **Voice and music for Long videos:** deliver a clean SFX-only MP4 + `CAPCUT/tts_*.srt` (100% phonetic) so the owner can record or generate the narration (Tool #3 `find_product_china-ytb9` with auto-ducking, or a real voice). Never claim narration exists if no audio file exists.

### 2.2 Independent EN market (Zero-Translation)
- The EN channel is an **independent international channel** competing with US/UK/global creators — **do not translate Vietnam-only topics** (e.g. no Long video about "nồm ẩm miền Bắc" or "snakes in Vietnam" for US viewers).
- **One story and one cultural context per language:** VI uses Vietnamese cases, units (`VND`, `°C`, `km`) and psychology; EN uses global/US/UK/EU events, international/US units (`USD`, `°F (°C)`, `mph`), global search intent and native YouTube voice with contractions (`don't`, `it's`, `here's`, `you'll`).
- **EN titles:** Shorts ≤ 55 chars · Long ≤ 60 chars · **never** episode codes (`#009`, `SH-014`, `EP.12`), **never** a channel-name suffix (`| Science Decoded`), **never** hashtags in the title.

---

## 3. VISUAL METHOD — 100% CODE LIVING WORLD, CINEMATIC REALISM (ALL CHANNELS)

- Inside every video (Shorts and Long, all 10 channels): **100% live code at 24 fps** — layered HTML5 Canvas 2D + CSS3 + SVG (+ WebGL / Three.js for real 3D), rendered by `render_chrome_24fps.mjs` (`google-chrome` + Node 22 → FFmpeg). Blender is allowed for 3D plates only if already installed and clearly better for the shot.
- **Inside the video:** zero AI-generated images, zero `<img>` tags. **Affiliate exception:** rights-cleared real product photos/clips (owner-shot or documented official media) — see `AFFILIATE_HANDBOOK.md` §6.
- **Thumbnails and banners:** built with HTML5 + CSS3 + SVG rendered in Chrome (sharp, huge high-contrast type, no overlaps). An AI base image (`image-generator`, zero text, zero mascot) may support a **thumbnail or banner only** — never the video body, and never as a fake product photo.
- **Realism bar (see handbook PART A.0):** ≥ 3 atmospheric depth layers, procedural surface materials, volumetric light and directional shadows, real physics (multi-layer Bézier fire + smoke + embers, reflective water with foam, soft steam), detailed architecture/objects/characters at Kurzgesagt / Vox / TED-Ed / National Geographic level.
- **Forbidden:** flat single-colour geometry pretending to be real objects, `✕`/`✓` cards, text circles instead of scenes, dashboard sliders/KPI boxes, crude PIL drawings, repeated dark-navy backgrounds, crude stick figures, presenters/mascots. If a task needs hands-on action, use a first-person (POV) hand only.
- **Camera language:** choose moves on purpose (establishing, wide, close-up, macro, dolly, orbit, crane, push-in, pull-out, rack focus, reveal, parallax, scale transition). Constant zoom is not a default. Avoid random, overly fast or disorienting motion; use easing and smooth trajectories. Strategic stillness is allowed when the environment stays alive.
- **Visual variety:** vary shot scale, angle, composition, light, density and transition across the video. Do not make every scene equally intense, equally bright, or the same kind (not all fly-throughs, not all infographics). Avoid overusing glow, bloom, lens effects and neon.
- **Information design:** labels, numbers and diagrams are allowed as overlays on a real scene — clear hierarchy, few words, inside safe margins, readable at output size. They never replace the scene.

### Unified safe zones (single source: `design_tokens.json`)
- **Shorts 9:16 (`1080 × 1920 px`):**
  - Top UI margin (keep empty): `y: 0..170`
  - Scene title / source label: `x: 100..940, y: 170..320`
  - Main stage: `x: 100..940, y: 340..1230`
  - Burned-in subtitle zone: `x: 120..920, y: 1260..1490`
  - **YouTube UI dead zones (forbidden):** `y > 1510`, and `x > 945` when `y > 680`.
  - **Affiliate note:** TikTok / Reels / Shopee overlays are similar; keep the same safe zones so one master works everywhere.
- **Long 16:9 (`1920 × 1080 px` — Soft CC, no burned-in subtitles):**
  - Chapter/source label zone: `x: 115..1805, y: 60..145`
  - Main cinematic stage: `x: 115..1805, y: 150..955`
  - **Soft CC:** never burn continuous subtitles into Long 16:9 (keep only animated labels/callouts/numbers); upload `phu_de_vi.srt` / `subtitles_en.srt` to YouTube Studio → Subtitles. Keep important information away from `y: 890..1020`, where the CC bar appears.

---

## 4. HUMAN EMOTIONAL VOICE & THE 2-LAYER SRT SYSTEM

### 4.1 Write for the ear (emotional wave and breathing rhythm)
- **Forbidden lecture/AI prose:** *"Thứ nhất là… Thứ hai là… Thứ ba là…"*, *"Đáng chú ý là…"*, *"Trong thế giới hiện đại ngày nay…"*, *"Have you ever wondered…"*, *"Let's dive in…"*.
- **Required emotional wave:** alternate short punchy sentences (5–10 words) with smooth explanations (12–18 words), natural pauses (comma, em dash `—`, ellipsis `…`), rhetorical questions that touch the listener's real experience.
- **Never split a Vietnamese compound word across two subtitle lines** (e.g. `dày / đặc`, `thông / minh`, `nhiệt / độ`, `mạch / máu`).

### 4.2 Two mandatory SRT layers + 100% phonetic TTS
1. **Layer 1 — display subtitles (`phu_de_vi.srt` & `subtitles_en.srt`):**
   - Keep proper scientific notation for the eye: `65W`, `25°C`, `CO₂`, `1,5 m²`, `12%/năm`.
   - Shorts: 1.5–3.5 s per cue (max 4.2 s), ≤ 2 lines × 36 chars (VI) / 38 chars (EN). Long: 2.0–4.5 s per cue, ≤ 2 lines × 44 chars.
   - **Never** let phonetic spellings (`độ xê`, `oai-phai`, `ki-lô-oát`) leak into the display file.
2. **Layer 2 — TTS files (`CAPCUT/tts_vi.srt`, `CAPCUT/loi_doc_vi.txt`, `CAPCUT/tts_en.srt`, `CAPCUT/narration_en.txt`):**
   - Convert **100% of units, symbols, numbers and English terms** into spoken form using `pronunciation_dict.json` and `tts_normalize.py`, e.g.:
     `W → oát` · `kW → ki-lô-oát` · `kWh → ki-lô-oát giờ` · `V → vôn` · `A → am-pe` · `Hz → héc` · `Ω → ôm` · `°C → độ xê` · `m² → mét vuông` · `CO₂ → khí xê ô hai` · `LED → lét` · `Wi-Fi → oai-phai` · `USB-C → u-ét-bê xê` · `OTP → ô tê pê` · `USD → đô la Mỹ` · `1,5 → một phẩy năm`.
   - Run `python3 02_HE_THONG/tools/qa_check.py --tts-srt ...` and reach **0 FAIL** before delivery.

### 4.3 3-Layer Audio Handoff Contract (Video SFX V4.1 ↔ TTS Studio `/tts`)
Every delivered episode works as **Layer 1** of a matched 3-layer broadcast mix (`48 kHz` stereo) completed in **TTS Studio (`/tts`, `find_product_china-ytb9`)**:
1. **Layer 1 — Video MP4 (`SFX V4.1` produced here):** 48 kHz stereo AAC 192k, peak **−20 to −24 dBTP**, **0 AI voice, 0 music**. Build clean environmental ambience + tactile object Foley + subtle transitions; **avoid heavy `<80 Hz` muddy rumble or tonal synth drones** so Layer 3 music never clashes.
2. **Layer 2 — Narration (TTS Studio `/tts`):** 1-click channel profile selects that channel's dedicated **Gemini Studio Voice** (VI or EN, `130%` voice volume, auto-fallback to gender-matched Edge Neural) synced to `CAPCUT/tts_*.srt`.
3. **Layer 3 — Channel BGM (TTS Studio `/tts`):** 2 curated **CC BY 4.0** tracks per channel (20 total in `design_tokens.json` → `tts_studio_audio`), pre-mastered to `−18 LUFS / −1.5 dBTP / 48 kHz`, mixed at `18%` with `2.2 kHz` vocal-pocket EQ + sidechain auto-ducking + full video-outro fade while preserving **100% of Video SFX V4.1** (`bgMode=mix`, `videoOriginalVolume=100%`).
- **Attribution rule:** Whenever a channel's CC BY 4.0 BGM track is used, include its exact 1-line `credit` (from `design_tokens.json` or the Copy Credit bar in `/tts`) in the video description (`noi_dung_dang_vi.txt` / `publishing_en.txt`) so monetization stays 100% YPP-safe.

---

## 5. OUTRO / SUBSCRIBE-FOLLOW CALL (SPOKEN, NATURAL · NEVER A CHANNEL LOGO)

- **Every video ends with a natural spoken invitation** (in the script, the display SRT and the TTS SRT), in the channel's own voice from `design_tokens.json`, **rewritten for this episode** (e.g. *"Nếu thấy hay và rõ ràng, bạn hãy cho kênh một lượt đăng ký để gặp lại ở tập sau nhé!"*). On AFF channels use a platform-neutral verb that works everywhere ("theo dõi kênh" / "follow") — see the affiliate handbook.
- **Never show the channel logo or avatar on the outro:**
  - Shorts (last 3–4 s): softly blurred final scene + a clean animated red subscribe button / bell + one short line of text. Zero logo, zero round avatar, zero mascot.
  - Long 16:9 (last 8–12 s): a clean end screen with exactly 2 empty slots for YouTube Studio's next-video cards + a spoken lead-in to the next video and subscribe. Zero logo.
- The `OUTRO_NO_LOGO` gate in `qa_check.py` blocks export if any logo/avatar element appears in the outro scene.

---

## 6. CHANNEL BANNER (`2560 × 1440 px`, readable on every device)

- **Full-bleed:** no small image strip on a flat background, no small rounded glass boxes, no presenter/mascot.
- **Mobile safe zone:** all text and key elements inside `x: 560..2000, y: 545..895` (within YouTube's `1546 × 423 px` safe area).
- **Very clear type, max 2 tiers:** channel name `116–148 px` (Bold/Black, contrast ≥ 10:1) + one 4–7 word slogan at `44–54 px`. No tiny 3rd/4th text tiers.

---

## 7. PUBLISHING OUTPUT (`noi_dung_dang_vi.txt` & `publishing_en.txt`)

Every episode uses exactly this copy-paste-once format (section headings stay exactly as below; the validator checks them):
1. **`1. TIÊU ĐỀ ĐỀ XUẤT TỐT NHẤT (AI CHỌN SẴN)`** (EN: `1. BEST RECOMMENDED TITLE`) + one short reason line + **4 extra title options** written as `Option 2:` … `Option 5:` (5 options total, 4 different psychological angles).
2. **Video description (paste straight into YouTube):** 2 keyword-rich opening lines, summary/chapters (Long), sources, and **3–5 hashtags on the last line inside the description block**. **Never** create a separate `HASHTAGS:` section.
3. **Pinned comment:** a discussion / pick-a-side question in the channel's voice.
- **AFF channels add:** the affiliate disclosure line next to the links, link placeholders supplied by the owner, and per-platform files (`publishing_tiktok_*.txt`, `publishing_shopee_*.txt`, `publishing_facebook_*.txt`) — see `AFFILIATE_HANDBOOK.md` §8. *(Paused while `AFF.phase.links_enabled` is false — BUILD-AUDIENCE phase, see `AFFILIATE_HANDBOOK.md` §0: no links, no cart, no disclosure, no product brief.)*

---

## 8. CHANNEL IDENTITY & THE TWO-AI MODEL

- Each channel locks its own **brand palette**, **font pair**, **visual DNA**, **voice and outro style**, **EN SEO strategy** and **monetization track** in `design_tokens.json`. Never copy one channel's template into another. The brand palette is for banners/branding; inside the video each episode uses its own natural palette.
- **Two independent full-stack AIs:** Claude and Antigravity each produce complete episodes A→Z (script, 2 SRT layers, storyboard, code, render, SFX V4.1, QA 0 FAIL, ZIP). The owner switches between them by quota; the workflow and the log are identical. **Never hand work off to the other AI** unless the owner explicitly asks for a phase split.

---

## 9. ACCEPTANCE GATES BEFORE DELIVERY (0 FAIL)

Run all four automatic checks with `qa_check.py`:
```bash
python3 02_HE_THONG/tools/qa_check.py --srt phu_de_vi.srt --tts-srt CAPCUT/tts_vi.srt --seo noi_dung_dang_vi.txt --layout _ho_so/layout_boxes_vi.json --locale vi --format short --channel <CODE>
python3 02_HE_THONG/tools/qa_check.py --srt subtitles_en.srt --tts-srt CAPCUT/tts_en.srt --seo publishing_en.txt --layout _ho_so/layout_boxes_en.json --locale en --format short --channel <CODE>
```
Required: **0 FAIL** + `ffprobe` checks pass + the contact sheet (5–6 frames, also viewed at 390 px) and thumbnails were **actually opened and inspected** (handbook PART H) before packaging the ZIP (each < 4 GB, FAT32 drive) and updating `NHAT_KY_KENH.md`, then run `python3 02_HE_THONG/tools/sync_all.py`.
