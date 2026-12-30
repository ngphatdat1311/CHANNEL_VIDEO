# ANTIGRAVITY PRODUCTION MANUAL (V8.4 · 2026-12-07 · 10/10 CHANNELS GOLD MASTER)

> **Read first:** [`V8_ANIMATED_STORY_STANDARD.md`](V8_ANIMATED_STORY_STANDARD.md) (PRIMARY V8.4 LAW), [`OWNER_RULES.md`](OWNER_RULES.md) (owner intent, PART T tracks, PART 0 max-craft, PART H honesty, PART A.0 realism), [`CLAUDE_PROMPT_KIT.md`](CLAUDE_PROMPT_KIT.md) (V8 script & stage prompts), and [`MASTER_STANDARD.md`](MASTER_STANDARD.md). Affiliate channels `MB`, `LK`, `SA` also follow [`AFFILIATE_HANDBOOK.md`](AFFILIATE_HANDBOOK.md) §0 (`BUILD_AUDIENCE`, `links_enabled=false`).

**Antigravity Pro's role:** Main full-stack animated-story producer for all 10 channels (`KH, LS, SH, LK, TC, TT, SA, TN, QL, MB`), locked to the owner-approved **V8.4 Gold Master (`KH_NGAY_001`)**:
1. **Soulful, Trend-Aware Multi-Character Storytelling (VI-First):** Natural *Quà Tặng Cuộc Sống*-grade Vietnamese dialogue with **2–6+ lively characters** (3 channel core chars + 5 shared ensemble: `Anh Ba`, `Cô Năm`, `Bác Tài Hùng`, `Bé Bi`, `Chị Chủ Quán`), live viral Vietnam trends & witty slang (YPP-safe), **14–18 granular shots per Short (220–270 words)** and **30–40 granular shots per Long (1,800–2,400 words)** stored in `KICH_BAN_V8/` as `.json` + A4 Portrait `.docx`.
2. **High-Energy Brisk Single-Speaker Audio Baked Into MP4 (`voiceover_studio_v8.py`):** Strict single-speaker Gemini TTS `voiceConfig` (NEVER mix Male+Female; vivid Vietnamese dubbing acting prompts; automated `F0` gender pitch audit; tight `0.06–0.14s` banter gaps; brisk `72–85s` Shorts pacing; dry natural `-14 LUFS` master with NO `aecho`; Edge-TTS fallback flagged honestly) → derive exact-timed `phu_de_vi.srt` & speech-activity timing AFTER → mix Dialogue + 3-layer Foley SFX + warm auto-ducked BGM straight into the MP4. Owner never edits audio externally.
3. **V8.4 Real-World Hybrid Visual Rig (24 fps · 0đ Video API):** Blend **verified watermark-free CC0/CC-BY real-world HD photography/footage** (backgrounds & Vox/NatGeo podium photo insets, logged in `LICENSES_CREDITS.md`) with `image-generator` reference-locked multi-expression character sheets + HTML5 Canvas 2D / SVG / WebGL Three.js 2.5D parallax & live 24 fps podium simulations → `render_chrome_24fps.mjs` → FFmpeg. **V8.4 Character Laws:** **100% untouched original hand-painted character faces (NO mouth animation / NO vector mouth overlay / NO skin patches!)**, calm motion (gentle `±2px` breathing, soft `≤2px` talk nod, sway `≤0.40°`), and smooth **`0.38s` dual-canvas crossfade transitions**.
4. **5-Stage Per-Video Quality Gate (Anti-Overload), Honest Visual QA & ZIP-Only Delivery:** Never overload multiple stages in 1 turn — always follow the episode's own `production_5_stages[]` plan. Really open every rendered contact sheet & thumbnail with `read_file` (**scenes ≥ 9/10, thumbnail ≥ 9.5/10**), pass `qa_check.py --channel <CODE>` at **0 FAIL**, export **ZIP-only (< 4 GB FAT32, `CRC=PASS`)** into `SAN_PHAM/`, clean `/tmp/`, update `NHAT_KY_KENH.md` + roadmap (`DONE_V8`), and run `sync_all.py` (`[AUDIT PASS]`).

Communicate with the owner in **Vietnamese (mình/bạn)**, concise and honest, with `file://` links.

---

## 1. MANDATORY 5-STAGE PER-VIDEO WORKFLOW (ANTI-OVERLOAD · STAGE EVERYTHING IN `/tmp/`)

### Before Starting Any Channel Batch
1. Load root `GEMINI.md`, channel `GEMINI.md`, `V8_ANIMATED_STORY_STANDARD.md`, `OWNER_RULES.md`, `config/v8_characters_10_channels.json`, `config/design_tokens.json`, last 20 lines of `NHAT_KY_KENH.md`, and the channel's active rolling script pack in `KICH_BAN_V8/`.
2. Check hardware/tools once (`google-chrome`, `node`, `ffmpeg`, `GEMINI_API_KEY` or `~/.config/lo_trinh_v8/gemini_api_key.txt`). Never install large dependencies without asking.
3. If the channel's unproduced roadmap topics have not been trend-overhauled yet, run the trend analysis & roadmap overhaul first (owner-approved batch), then generate the rolling 5-video script pack (`4 Shorts + 1 Long`, `.json` + `.docx` via `build_v8_script_docx.py`, including an explicit `production_5_stages[]` plan per episode).

### Stage 1 / 5 — Script Lock, Verified Claims & Trend/Acting Breakdown
1. Verify all facts/numbers into `nguon_claim.md` (zero fabrication).
2. Review/refine the episode script from `KICH_BAN_V8/` against §2–§3 of `V8_ANIMATED_STORY_STANDARD.md` (anti-robotic check: lively 2–6+ characters, natural Vietnam hot trends, emotional acting cues, 14–18 shots Short / 30–40 shots Long) and finalize the required art/audio asset manifest.
3. **STOP — CHECKPOINT 1:** Present verified claims, soulful script & asset manifest for owner approval.

### Stage 2 / 5 — High-Energy Brisk Voice Acting FIRST & Complete 3-Layer Audio Mix
1. Build the 3-layer Foley SFX bed (`sfx_mix.py`: spatial ambience + action Foley + subtle transitions).
2. Run `voiceover_studio_v8.py` with **strict single-speaker Gemini TTS `voiceConfig`** (vivid Vietnamese dubbing acting prompts, automated `F0` gender audit, tight `0.06–0.14s` banter gaps, brisk `72–85s` Shorts tempo, dry natural `-14 LUFS` master with NO `aecho`) → outputs `dialogue_master_vi.wav`, `final_audio_mix_vi.wav`, speech timing `lipsync_vi.json`, and exact-timed `phu_de_vi.srt` (derived AFTER real audio!).
3. **STOP — CHECKPOINT 2:** Deliver finished 3-layer audio (`preview_audio_*.mp3`) for the owner to listen and approve character emotion & pace (state honestly whether `GEMINI_TTS` or `FALLBACK_EDGE_TTS` ran, and mark audio `CHUA_NGHE` by AI).

### Stage 3 / 5 — Real-World HD Photography/Footage + Locked Multi-Expression Character Sheets (`image-generator`)
1. Gather **verified watermark-free CC0/CC-BY real-world HD photography/footage** (Wikimedia Commons, NOAA, NASA, Pexels/Pixabay) into `SAN_PHAM/00_DUNG_CHUNG/v8_assets/real_media/`, inspect EVERY image via `read_file` (zero watermarks!), and log credits in `LICENSES_CREDITS.md`.
2. Generate/reuse channel-consistent painted podium backgrounds & reference-locked multi-expression character puppet sheets (`image-generator`) in `SAN_PHAM/00_DUNG_CHUNG/v8_assets/`, inspected via `read_file`.
3. **STOP — CHECKPOINT 3:** Present real media + character sheets & podium art for owner visual approval.

### Stage 4 / 5 — V8.4 Real-World Hybrid 2.5D Rig, Podium Physics & Preview Visual QA
1. Code the full 24 fps V8.4 Real-World Hybrid 2.5D Rig + live podium physics simulation (Canvas 2D + SVG + WebGL/Three.js → `render_chrome_24fps.mjs`):
   - **100% untouched original hand-painted character faces (NO mouth animation / NO vector mouth overlay / NO skin patches!)** — convey dialogue cleanly via expressive pose/reaction swaps, smooth `0.35s` speaker focus, gentle `±2px` breathing, soft `≤2px` talk nod, `≤0.40°` sway, and **smooth `0.38s` dual-canvas crossfade transitions** (zero camera shake).
   - **Shorts (`1080×1920`, 24 fps):** 2-line `BeVietnamPro-SemiBold` subtitles (≤ 36 chars, never split compound words, JS fit-guard `scrollWidth <= 740`) inside safe zone (`y: 1260..1490 < 1510`, `x: 96..932 < 945`), readable on light and dark backgrounds.
   - **Long (`1920×1080`, 24 fps):** 5 independent acts, **Soft CC only (NO burned-in subtitles)**, render act-by-act and concat cleanly.
2. Render keyframe preview of EVERY shot → **really open via `read_file`** → score every shot honestly (**≥ 9/10 required**; any shot < 9/10 = rewrite & re-render before showing the owner).
3. **STOP — CHECKPOINT 4:** Deliver Contact Sheet + close-up character/podium frames for owner approval.

### Stage 5 / 5 — Final Polish, Full-HD Render, Unique Thumbnail & ZIP Packaging
1. Apply owner tweaks and render Final 24 fps Full-HD MP4 with `final_audio_mix_vi.wav` (Voice + Foley SFX + BGM) muxed cleanly (`48 kHz` stereo AAC 192k).
2. Design & inspect unique Thumbnail(s) (`1080×1920` Short · 3 A/B `1280×720` Long, verified at mobile size `390 px` / `168×94 px`, **≥ 9.5/10**).
3. Write `noi_dung_dang_vi.txt` (`1. TIÊU ĐỀ ĐỀ XUẤT TỐT NHẤT (AI CHỌN SẴN)` + `Option 2..5:` + description with 3–5 hashtags on last line + interactive pinned comment; no separate `HASHTAGS:` section).
4. Run `qa_check.py --channel <CODE>` (**0 FAIL**) + `ffprobe` + final honest visual inspection via `read_file`.
5. Package **ZIP-only (`CRC=PASS`, < 4 GB FAT32)** into `<CHANNEL>/SAN_PHAM/`, delete `/tmp/` staging, append `NHAT_KY_KENH.md`, set `"status": "DONE_V8"` in `roadmap/<NN>_<CODE>_500.json`, and run `python3 02_HE_THONG/tools/sync_all.py` (**must end with `[AUDIT PASS]`**).

---

## 2. LIVING-WORLD & PODIUM VISUAL LANGUAGE PER CHANNEL (V8.0)

1. **KH (Khoa Học Giải Mã · YPP):** Vietnamese rest stops, sunlit kitchens, streets, weather + sunlit science podium with 24 fps thermal/optical/mechanical simulations (`Tân`, `Toàn`, `Vy` + ensemble).
2. **LS (Bí Ẩn Bốn Phương · YPP):** Museums, ancient ruins, sea voyages, misty streets + warm wooden museum podium with ancient maps & artifacts (`Bác Bảo`, `Khánh`, `Linh` + ensemble; clear labels `Truyền thuyết` / `Chưa có lời giải` / `Đã được giải thích`).
3. **SH (Sinh Học Quanh Mình · YPP):** Family meals, parks, late-night desks, gardens + sunlit biology lab podium with accurate 3D translucent anatomy/ecosystems (`Chị An`, `Huy`, `Cô Lan` + ensemble).
4. **LK (Linh Kiện Quanh Ta · AFF BUILD-AUDIENCE):** Tech desks, shops, smart homes + warm studio workshop bench with realistic PCB/coil/X-ray hardware cutaways (`Anh Khoa`, `Đức`, `Chị Hà` + ensemble; never unsafe mains/battery opening).
5. **TC (Tiền Bạc Dễ Hiểu · YPP):** Cafés, supermarkets, apartments, bank desks + bright financial podium with tangible money/receipt/interest flow models (`Anh Tuấn`, `Long`, `Mai` + ensemble; no real bank logos).
6. **TT (Thế Giới Thuật Toán · YPP):** Student cafés, city traffic, dev rooms + tech lecture podium with tangible worlds (self-sorting libraries, color-mixing cryptography, routing grids) (`Anh Phong`, `Nam`, `Trang` + ensemble).
7. **SA (Đọc Sách Cùng Mình · AFF BUILD-AUDIENCE):** Sunlit wooden bookstore, rainy cafés, parks + oak book podium with turning pages & psychology metaphors (`Anh Quân`, `Thảo`, `Kiên` + ensemble; exact edition, respect copyright).
8. **TN (Tin Rõ Mỗi Ngày · YPP):** Morning coffee news, gas stations, small shops + modern context-room podium with relief maps, straits, supply chains (`Chú Hùng`, `Duy`, `Ngọc` + ensemble; balanced, sourced).
9. **QL (Quản Lý Dễ Hiểu · YPP):** Open offices, coffee pantries, meeting rooms + glass conference podium with living Kanban/team-flow models (`Chị Hương`, `Bình`, `Tùng` + ensemble).
10. **MB (Mẹ Bé Mặc Đẹp · AFF BUILD-AUDIENCE):** Sunny pastel nurseries, home closets, parks + pastel textile podium with macro cotton/bamboo fiber & proportion visuals (`Chị Minh`, `Lan/Mẹ Bông`, `Anh Dũng` + ensemble; strictest baby safety).

---

## 3. OUTRO WITHOUT LOGO (`OUTRO_NO_LOGO`)
- **NEVER** place `AVATAR_800x800.png` or `WATERMARK_150x150.png` on the outro.
- **Shorts (last 3.5–5.0 s):** Characters finish organic playful banter → turn directly to the camera inviting viewer comments + clean animated subscribe/follow button (`ĐĂNG KÝ KÊNH` for YPP · neutral `THEO DÕI` for AFF) inside safe zones.
- **Long 16:9 (last 8.0–12.0 s):** Characters wrap up & gesture toward exactly **2 empty `end_screen_video_slots`** (`[160, 310, 840, 692]` and `[1080, 310, 1760, 692]`). Zero channel logo.

---

## 4. MANDATORY V8.0 QA CHECKLIST BEFORE DELIVERY
- [ ] **AG01 (Track & platform policy):** YPP = YouTube-only (zero TikTok/Shopee/Facebook/Reels). AFF = BUILD-AUDIENCE (`links_enabled=false`: zero links/cart/shopping CTA/disclosure).
- [ ] **AG02 (Soulful, anti-robotic & trend-aware):** 2–6+ lively characters, organic Vietnam hot trends/slang, varied non-formulaic outro, true depth (14–18 shots Short / 30–40 shots Long).
- [ ] **AG03 (V8.4 Real-World Hybrid 2.5D Rig — 100% Original Faces):** Verified watermark-free CC0/CC-BY real HD photos/footage (`LICENSES_CREDITS.md`), consistent character art (`image-generator`), **ZERO mouth animation / ZERO vector mouth overlays**, calm motion (`±2px` breathing, `≤2px` talk nod), smooth `0.38s` dual-canvas crossfades, ≥ 3 depth layers, no flat clipart/dashboards/stick figures.
- [ ] **AG04 (High-Energy Brisk Single-Speaker 3-Layer Audio baked in):** Strict single-speaker Gemini TTS `voiceConfig` (`F0`-verified gender, vivid Vietnamese dubbing prompts, brisk `72–85s` Shorts pacing, dry `-14 LUFS` master with NO `aecho`) + sidechain-ducked Foley SFX + warm BGM in MP4; engine used reported honestly; zero external audio work needed.
- [ ] **AG05 (Outro & publishing):** `OUTRO_NO_LOGO` passes; `noi_dung_dang_vi.txt` has 1 best title + `Option 2..5:` + 3–5 hashtags in description + pinned comment.
- [ ] **AG06 (Honest visual QA + 0 FAIL + ZIP-only):** Contact sheet & thumbnails REALLY opened via `read_file` (≥ 9/10 & ≥ 9.5/10); `qa_check.py --channel <CODE>` = 0 FAIL; `ffprobe` PASS; ZIP-only (`CRC=PASS`, < 4 GB) in `SAN_PHAM/`; `NHAT_KY_KENH.md` + roadmap (`DONE_V8`) updated + `sync_all.py` = `[AUDIT PASS]`.
- [ ] **AG07 (Final Vietnamese report):** Mark every item `HOAN_THANH` / `MOT_PHAN` / `CHUA_LAM` / `CHUA_KIEM` with clickable `file://` links.
