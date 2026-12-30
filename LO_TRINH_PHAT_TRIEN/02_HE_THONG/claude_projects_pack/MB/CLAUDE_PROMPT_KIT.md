# AI SCRIPTWRITING & PRODUCTION PROMPT KIT — V8.4 REAL-WORLD HYBRID GOLD MASTER (2026-12-07)

> **Applies to BOTH Antigravity & Claude across all 10 channels.**
> **Read first:** [`V8_ANIMATED_STORY_STANDARD.md`](V8_ANIMATED_STORY_STANDARD.md) (PRIMARY V8.4 LAW), [`OWNER_RULES.md`](OWNER_RULES.md), and `02_HE_THONG/config/v8_characters_10_channels.json`.
> **Affiliate channels (`MB`, `LK`, `SA`):** also apply [`AFFILIATE_HANDBOOK.md`](AFFILIATE_HANDBOOK.md) §0 (`BUILD_AUDIENCE` phase: NO links, NO cart, NO shopping CTA, NO disclosure until `links_enabled = true`).

---

## 0. GOLDEN RULES FOR WRITING SOULFUL V8.0 SCRIPTS THAT AI CAN ANIMATE AT 10/10

A great V8.0 video starts with an **extraordinary, alive, director-grade script**. If the script is stiff, short, or robotic ("cơ cấu"), the resulting animation and voice acting will feel lifeless. Follow these 8 non-negotiable rules:

1. **Anti-Robotic & Alive ("Có hồn — Cấm cơ cấu"):** Write like an award-winning Vietnamese comedy-edu animated series (*Quà Tặng Cuộc Sống* meets viral Gen-Z/millennial storytelling). Characters tease each other, interrupt, laugh, panic, whisper, and react emotionally — NEVER stiff textbook Q&A.
2. **2–6+ Characters Per Episode (NEVER boxed to just 2!):** Combine the channel's 3 core characters with `shared_vietnamese_ensemble` (`Anh Ba`, `Cô Năm`, `Bác Tài Hùng`, `Bé Bi`, `Chị Chủ Quán`) and local situational extras so every scene feels like real Vietnam.
3. **Mandatory Hot Trends & Witty Everyday Slang (YPP-Safe):** Before writing any rolling 5-video pack, check live Vietnamese viral trends/memes/slang (e.g., trend *"Anh Ba"*, *"vãi cả chưởng"*, *"tới công chuyện"*, *"ảo thật đấy"*, *"ủa alo"*, *"chấn động"*) and weave them naturally with comedic timing and matching vocal acting.
4. **Voice Acting FIRST (NEVER read subtitles!):** Write spoken Vietnamese with interjections (*"Ái chà chà"*, *"Ối giời ơi"*, *"Hả?!"*, *"Hehe"*), laughs, gasps, tempo shifts, and explicit Gemini TTS acting instructions per line. Keep `text_display` clean and `text_tts` 100% phonetic (numbers, units, foreign words spelled out). Subtitles are timed AFTER the real audio is synthesized.
5. **Granular Frame-by-Frame Control (NO compressed summaries!):**
   - **Short (`75–85 s`):** Minimum **14–18 shots** (3–6 s/shot), **220–270 spoken Vietnamese words**.
   - **Long (`10–15 min`):** Full **5 Acts × 6–8 shots/act = 30–40 shots minimum**, **1,800–2,400 spoken Vietnamese words**.
6. **Direct Every Pose, Real-World Visual & Emotion (V8.4 — NO Mouth Animation!):** Every shot specifies: exact real-world HD background/photo inset or painted podium setting, camera angle & smooth motion (zero choppy shake), frame-by-frame visual action & 24 fps podium physics simulation, exact hand-painted character pose/expression swap (100% untouched original faces — **ZERO animated mouth overlays**), and 3-layer audio (Ambience / Foley / BGM).
7. **Organic Ending + `OUTRO_NO_LOGO`:** Vary character banter naturally per episode before turning to the camera to invite comments. Zero channel logo in the outro.
8. **Zero Fabrication & Track Safety:** Log every fact/number in `verified_claims[]`. YPP channels (`KH LS SH TC TT TN QL`) = **YouTube only** (ZERO mentions of TikTok/Shopee/Facebook/Reels). AFF channels (`MB LK SA`) = **BUILD-AUDIENCE** (value-first, zero links/cart/shopping CTA/disclosure).

---

## PROMPT 1 — PHASED ROADMAP TREND OVERHAUL (BEFORE SCRIPTING EACH CHANNEL)

```markdown
You are the Viral Trend Strategist & Creative Director for channel [CHANNEL_CODE] ([CHANNEL_NAME_VI]).
Read: `02_HE_THONG/roadmap/[NN]_[CODE]_500.json`, `02_HE_THONG/rules/V8_ANIMATED_STORY_STANDARD.md`, and `02_HE_THONG/config/v8_characters_10_channels.json`.

TASK: Analyze 2026–2027 Vietnamese viral trends & search demand and overhaul ONLY the UNPRODUCED (`PLANNED`) episodes in this batch (NEVER modify or delete any episode whose status starts with `DONE`).
1. Research current hot Vietnamese social trends, memes, catchphrases, and everyday life pain points relevant to [CHANNEL_CODE]'s strict DNA boundary (zero overlap with the other 9 channels).
2. For each unproduced episode in the batch, upgrade weak/textbook titles into irresistible, high-CTR everyday paradox/story hooks (≤ 60 chars VI, zero episode codes, zero clickbait lies) and attach a lively multi-character Vietnamese opening situation.
3. Preserve exact roadmap counts (`450 Shorts + 50 Longs = 500`, zero duplicates across all 5,000 videos) and run `python3 02_HE_THONG/tools/check_roadmap.py --master` to verify 0 errors.
```

---

## PROMPT 2 — ROLLING 5-VIDEO ULTRA-DETAILED SCRIPT PACK (`4 SHORTS + 1 LONG`, JSON + WORD `.docx`)

```markdown
You are the Showrunner, Animation Director & Lead Dialogue Writer for channel [CHANNEL_CODE] ([CHANNEL_NAME_VI]).
Read:
- `02_HE_THONG/rules/V8_ANIMATED_STORY_STANDARD.md` (especially §2 Soulful Law & §3 Bad vs Good Masterclass)
- `02_HE_THONG/config/v8_characters_10_channels.json` (channel 3 core characters + 5 shared ensemble: Anh Ba, Cô Năm, Bác Tài Hùng, Bé Bi, Chị Chủ Quán)
- `02_HE_THONG/roadmap/[NN]_[CODE]_500.json` (select ONLY the next 4 UNPRODUCED Shorts + next 1 UNPRODUCED Long — NEVER script DONE episodes!)

TASK: Write the Rolling 5-Video Ultra-Detailed Script Pack (`KICH_BAN_5_VIDEO_DOT_XX_[CODE].json`) so any AI can animate every single frame at 10/10 quality, then compile the owner's A4 Landscape Word file via:
`python3 02_HE_THONG/tools/build_v8_script_docx.py --json 01_KENH/[CHANNEL_DIR]/KICH_BAN_V8/KICH_BAN_5_VIDEO_DOT_XX_[CODE].json`

MANDATORY QUALITY BARS:
1. EVERY Short: 14–18 granular shots (3–6 s/shot), 220–270 Vietnamese spoken words, 3–5 lively characters (core + ensemble), ≥ 1 natural Vietnamese hot-trend catchphrase/meme woven organically, vivid everyday opening → Mentor podium with 24 fps living simulation + funny interruptions → real-world payoff → natural non-formulaic banter + viewer comment CTA (`OUTRO_NO_LOGO`).
2. EVERY Long: Full 5 Acts, 30–40 granular shots minimum, 1,800–2,400 Vietnamese spoken words, Soft CC (no burned-in subtitles), 3 distinct A/B Thumbnail briefs (`1280×720`), 2 empty End Screen slots (`OUTRO_NO_LOGO`).
3. EVERY shot MUST include:
   - `scene_id`, `beat`, `time_est`
   - `location_and_lighting` (exact Vietnamese setting, time of day, FG/MG/BG 3 depth layers, lighting & natural color script)
   - `camera_and_motion` (Wide / Medium Two-Shot / OTS / Dramatic Close-Up / Podium Cutaway / Shake / Dolly / Transition)
   - `visual_details_frame_by_frame` (second-by-second visual action, props, particle physics, exact 24 fps podium simulation)
   - `dialogues[]`: `speaker`, `speaker_name`, `facial_expression_and_gesture` (explicit expression + body acting + mouth-viseme cues), `voice_emotion_direction` (rich Gemini TTS acting direction: tone, laugh/gasp, speed, regional warmth, trend punchline delivery), `text_display`, `text_tts` (100% phonetic Vietnamese), `pause_after_s`
   - `audio_3_layers`: `ambience`, `foley_sfx`, `bgm_mood`
4. Include `verified_claims[]` (zero fabricated facts), unique `thumbnail_brief`, complete `publishing_kit` (1 best title + 4 options + description with 3–5 hashtags + interactive pinned comment), AND a mandatory **`production_5_stages[]` array** spelling out the exact deliverables, character voices, 2D art assets, podium simulations, and checkpoints for **Stage 1/5 through Stage 5/5** of THAT exact video. Zero raw `**` markdown inside JSON string values!
```

---

## PROMPT 3 — 5-STAGE PER-VIDEO EXECUTION PROMPTS (ANTI-OVERLOAD · ANTIGRAVITY & CLAUDE)

### Stage 1 / 5 — Script Lock, Verified Claims & Trend/Acting Breakdown
```markdown
Run STAGE 1/5 for episode [EPISODE_CODE] on channel [CHANNEL_CODE]:
1. Load the episode and its `production_5_stages[0]` plan from `01_KENH/[CHANNEL_DIR]/KICH_BAN_V8/KICH_BAN_5_VIDEO_DOT_XX_[CODE].json`.
2. Verify all facts/numbers into `nguon_claim.md`, confirm soulful multi-character banter (2–6+ chars, live Vietnam trends, 14–18 shots Short / 30–40 shots Long), and list exact required art & SFX assets.
3. STOP AT CHECKPOINT 1 for owner review before Stage 2/5.
```

### Stage 2 / 5 — High-Energy Brisk Single-Speaker Voice Acting FIRST & 3-Layer Audio Mix
```markdown
Run STAGE 2/5 for episode [EPISODE_CODE] on channel [CHANNEL_CODE]:
1. Follow `production_5_stages[1]` in the episode script. Extract `dialogue_[EPISODE_CODE].json` and synthesize the 3-layer Foley SFX bed (`sfx_mix.py`).
2. Run `voiceover_studio_v8.py` using STRICT single-speaker Gemini TTS `voiceConfig` (NEVER mix Male+Female; vivid Vietnamese dubbing acting prompts; automated `F0` gender audit; tight `0.06–0.14s` banter gaps; brisk `72–85s` Shorts pacing; dry `-14 LUFS` master with NO `aecho`) → outputs `dialogue_master_vi.wav`, `final_audio_mix_vi.wav`, speech timeline `lipsync_vi.json`, `preview_audio_*.mp3`, and exact-timed `phu_de_vi.srt`.
3. STOP AT CHECKPOINT 2: Present the finished 3-layer audio for the owner to listen & approve character emotion & pace (flagging honestly if Gemini TTS or Edge-TTS fallback ran).
```

### Stage 3 / 5 — Verified Real-World HD Media + Locked Character Sheets (`image-generator`)
```markdown
Run STAGE 3/5 for episode [EPISODE_CODE] on channel [CHANNEL_CODE]:
1. Follow `production_5_stages[2]` in the episode script. Gather verified watermark-free CC0/CC-BY real-world HD photography/footage (`v8_assets/real_media/`, logged in `LICENSES_CREDITS.md`) and generate/verify painted podium backgrounds & reference-locked multi-expression character sheets (`image-generator`) in `SAN_PHAM/00_DUNG_CHUNG/v8_assets/`.
2. Open and inspect EVERY real photo and generated art asset via `read_file` (0 watermarks, 100% character consistency).
3. STOP AT CHECKPOINT 3: Present all real media, backgrounds & character sheets for owner approval.
```

### Stage 4 / 5 — V8.4 Real-World Hybrid 2.5D Rig, Podium Physics & Preview Visual QA
```markdown
Run STAGE 4/5 for episode [EPISODE_CODE] on channel [CHANNEL_CODE]:
1. Follow `production_5_stages[3]` in the episode script. Code the full 24 fps V8.4 Real-World Hybrid 2.5D Rig + live podium physics (HTML5 Canvas 2D + SVG + WebGL/Three.js → `render_chrome_24fps.mjs`) with **100% untouched original hand-painted character faces (NO mouth animation / NO vector mouth overlay / NO skin patches!)**, expressive pose swaps, smooth `0.35s` speaker focus, calm motion (`±2px` breathing, `≤2px` talk nod, `≤0.40°` sway), buttery `0.38s` dual-canvas crossfade transitions, and readable 2-line `BeVietnamPro-SemiBold` subtitles (Shorts only; Soft CC for Long).
2. Render keyframe previews of EVERY shot, REALLY OPEN every frame via `read_file`, and polish until EVERY scene scores ≥ 9/10.
3. STOP AT CHECKPOINT 4: Present the Contact Sheet and key close-ups/podium shots to the owner for visual approval.
```

### Stage 5 / 5 — Final Polish, 24fps Full-HD Render, Unique Thumbnail & ZIP Packaging
```markdown
Run STAGE 5/5 for episode [EPISODE_CODE] on channel [CHANNEL_CODE]:
1. Follow `production_5_stages[4]` in the episode script. Apply any owner tweaks from Stage 4/5 and render Final 24 fps Full-HD MP4 (`1080×1920` Short / `1920×1080` Long) with `final_audio_mix_vi.wav` (Voice + Foley SFX + BGM) baked straight in.
2. Design & inspect unique Thumbnail(s) (≥ 9.5/10, checked at mobile size `390 px` Short / `168×94 px` Long) and export `noi_dung_dang_vi.txt`.
3. Run `qa_check.py --channel [CODE]` (0 FAIL) + `ffprobe` + honest visual QA → package ZIP-only (`CRC=PASS`, < 4 GB FAT32) into `SAN_PHAM/`, clean `/tmp/`, append `NHAT_KY_KENH.md`, set `"status": "DONE_V8"` in `02_HE_THONG/roadmap/[NN]_[CODE]_500.json`, and run `python3 02_HE_THONG/tools/sync_all.py` (`[AUDIT PASS]`).
```
