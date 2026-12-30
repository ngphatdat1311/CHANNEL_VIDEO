# V12.0 MASTER CONSTITUTION — SINGLE SOURCE OF TRUTH (ALL 10 CHANNELS · SHORTS & LONG)

> **Effective Date:** `2026-12-20` (V12.2 Owner Style & 2-Voice Lock) · **Applies to:** ALL 10 channels (`KH, LS, SH, LK, TC, TT, SA, TN, QL, MB`) · Both Antigravity & Claude.
> **Purpose:** Consolidates & replaces all conflicting legacy clauses accumulated across V5–V11 into **12 contradiction-free supreme laws**. Whenever an older document (`V9`, `V10`, `BAI_HOC_KENH.md`, or `AI_HANDOVER.md`) conflicts with this Constitution, **V12.0+ wins unconditionally**. Historical verbatim owner directives remain preserved in `OWNER_RULES.md`.

---

## §0.1 OWNER STYLE & 2-VOICE DIRECTIVE (LOCKED 2026-12-20 — HIGHEST PRIORITY)
- **Unified 2-Voice System (ALL 10 Channels):** Instead of 10 separate voices, ALL 10 channels use **exactly 2 owner-approved voices** on `gemini-3.1-flash-tts-preview` (`1.00×` natural warm storytelling):
  - **Female (`--gender female`):** **`Aoede`** *(Fallback VieNeu: `Ngọc Huyền`)* — default for `MB, SA, SH, QL`, or any episode where a warm female storyteller fits best.
  - **Male (`--gender male`):** **`Puck`** *(Fallback VieNeu: `Minh Triết`)* — default for `KH, LK, TT, TC, TN, LS`, or any episode where an engaging male storyteller fits best.
- **Clean Real-Footage Editorial Style (modeled on `oZFlz6ebtw0`):**
  - **Shorts 0–3s Hook Card:** Crisp rounded **`#FFD60A` yellow card** with bold black 2-line hook text (`drawYellowHookCard`) in the top-center safe zone (`0–3.1s`), then cleanly fades out.
  - **Shorts Subtitles:** 1 clean line (`3–5` words/cue), bold white text + thick crisp black outline, **active word highlighted in `#FFD60A` bright yellow** (`drawKineticSubtitleV12`, `stripAlpha: 0`, zero dark pill box, synced via `faster-whisper large-v3-turbo`).
  - **Visual Balance & Zero Clutter:** Drop cluttered stickers/memes. Lifestyle/story channels (`SA, MB, QL, TC`) run **85–95% clean real footage** (`2.5–3.5s/cut`, warm calm BGM); mechanism/map channels (`KH, LK, SH, TT, TN, LS`) run **70–80% clean real footage + 20–30% minimal clean explanatory models/maps** only where deep explanation adds YPP uniqueness.

## §0.2 ZERO-JITTER CODED-MODEL & MOTION SMOOTHNESS LAW (LOCKED 2026-12-20 — ALL 10 CHANNELS)
- **Root-Cause Permanent Fix (Owner caught stutter/jitter on coded models):** NEVER ship coded models that stutter, shimmer, or freeze!
  1. **Synchronous Canvas Capture + Intra-Only Concat (`render_parallel_v12.mjs` V12.3):** Always render `<canvas>` scenes with synchronous `canvas.toDataURL` (zero `Page.captureScreenshot` compositor race, zero frozen duplicate frames!) and intra-only (`-g 1 -bf 0`) worker chunks re-encoded cleanly into Rec.709 (NEVER `-c:v copy` concat across B-frame chunks!).
  2. **2× Supersampled Offscreen Map/Diagram Zoom:** NEVER re-project D3-Geo 50m TopoJSON polygons per-frame during a camera zoom/pan (causes border shimmer!). Pre-render high-res map/diagram layers onto an offscreen **2× supersampled canvas** with `imageSmoothingQuality = 'high'` and animate smooth sub-pixel bilinear pan/zoom via `drawImage()`, drawing crisp vector routes/labels cleanly on top.
  3. **Fixed-Anchor Typography (Zero Shaky Counters):** NEVER animate rolling numbers next to a unit label in a proportional font (`848 -> 855 -> 861` shakes the unit word left/right every frame!). Lock fixed-anchor coordinates or use smooth opacity/slide-up reveals for final verified numbers.
  4. **Mandatory Pre-Delivery Motion Smoothness, Bitrate-VBV & Cultural Audit (Đợt 5/5):** Before packaging ANY episode across all 10 channels: (a) encode final MP4 with **Hardware-Safe Broadcast VBV & GOP** (`-profile:v high -level 4.0 -crf 21 -maxrate 5000k -bufsize 10000k -g 60 -bf 2`, avg `~3.8–5.0 Mbps`, `~28–36 MB`/Short — NEVER export `9–12 Mbps` / `-g 250` spikes that cause USB/player frame drops!); (b) speed-match `24/25fps` real clips natively (`setpts`) instead of `fps=30` frame-duplication judder; (c) run `qa_check.py --video` (`0` Zero-Jitter FAIL, `0` duration drift) and reject foreign street/station signs on Vietnam topics!

---

## THE 12 SUPREME LAWS OF V12.0

### 1. 10 Independent Studios & YPP Inauthentic Content Shield (2026+ Swap-Test Proof)
- Operate all 10 channels in parallel with **zero cross-channel visual or structural blending**. Every channel must pass YouTube's **"Swap Test"** (never interchangeable templates).
- **4 Strictly Separated Visual Component Ecosystems (NEVER cross-pollinate!):**
  1. **Science & Tech (`KH`, `LK`, `TT`):** Kinetic Lab / Hardware Teardown — PBR cutaways, machined gauges, circuit/algorithm diagrams.
  2. **Archival & Documentary (`LS`, `TN`):** Documentary Investigation — D3-Geo maps, paper highlight strokes, DSLR shutters, wax seals.
  3. **Editorial Lifestyle & Culture (`MB`, `SA`):** Sunlit Kinfolk / Poetic Film — fabric tape measures, linen cards, Polaroids, soft typography (**HARD BAN on industrial pressure gauges from `KH`!**).
  4. **Modern Explainer Satire (`SH`, `TC`, `QL`):** SEM microscopy (`SH`), torn receipts & rolling odometer numbers (`TC`), workplace subtext whiteboards (`QL`).

### 2. Retention-First Endings (Retires Legacy V5.1 Mandatory Outro CTA!)
- **Shorts (`9:16`):** **STOP** forcing `"Bình luận bên dưới & đăng ký kênh nha!"` in the last 2 cues (which kills Shorts Loop Rate and fails YouTube's Swap Test). Rotate across **4 Retention Endings**:
  1. **Seamless Loop** (final phrase flows directly into `0:00`),
  2. **Identity Split Debate** (sharp 1.5s two-sided stance without saying *"bình luận/đăng ký"*),
  3. **Cliffhanger Bridge** (points to a Related Long video),
  4. **Mic-Drop Punchline** (high share/save value).
- **Long (`16:9`):** Use natural episode-specific Binge-Session bridges or debate questions.
- **`OUTRO_NO_LOGO` remains permanent** on all Shorts & Long.

### 3. Mandatory Fact-Check Audit Trail (`nguon_claim.md`)
- Every episode MUST include **`≥ 2` real, clickable primary source URLs (`https://...`)** in `nguon_claim.md` (strict `HARD FAIL` on `qa_check.py --claims`, especially critical for YMYL niches `SH, TC, MB, TN`).
- Competitor benchmarking (Đợt 1/5) must log real competitor references (URLs/measured pacing/weaknesses to beat), never generic channel-name placeholders.

### 4. 100% Real-Photography Thumbnails & Hard Aspect-Ratio Lock
- Thumbnails across all 10 channels MUST use **100% authentic high-contrast real photography** (zero coded diagrams/vector grids/outer border frames/CSS UI boxes/AI gibberish) + `1–3` huge clean words.
- **Hard Dimension Lock (`qa_check.py --thumbnail`):**
  - **Shorts:** Strictly vertical **`1080×1920` (`9:16`)** — horizontal thumbnails on Shorts = **HARD FAIL**.
  - **Long:** Strictly horizontal **`1280×720` (`16:9`)** (3 A/B variants), file size **`≤ 2.0 MB`**.

### 5. Studio Photorealistic Coded Models & Zero AI-Theme / Zero HUD-Pill Lock
- Maintain **Tri-Layer Hybrid Cinema** (`~55–60%` non-repeating real HD footage + `~35–40%` studio-grade photorealistic sub-pixel coded models + clean editing).
- **HARD BANS (auto-checked by `qa_check.py --video`):**
  - ZERO dark-navy glowing AI themes (`#09101E / #0D1B2A`), ZERO neon `shadowBlur`, ZERO dark rounded UI cards (`01/02/03`), ZERO bright-clip → dark-code clashes.
  - ZERO top-center AI status **HUD Pill badges (`• ...`)**!
  - ZERO crude "MS Paint" primitives (flat 6-vertex polygons, 3 concentric ovals for fire, flat spiral coils).
  - ZERO raw FFmpeg `zoompan` integer jitter, sinusoidal wobble, or tilted `rotate` gimmicks.
  - Numbers animated on screen MUST match on-screen headlines and spoken audio at every moment (no `21%` progress bar sitting above a `90%` label!).

### 6. Vietnam-First Cultural Authenticity & Anti-Repetition Media Pool
- For Vietnamese everyday topics (`KH, MB, TC, SH, QL`), filter out mismatched Western/Dubai skylines, European emergency uniforms, and Western reaction stock. Prioritize **Vietnam / Southeast Asia / East Asia / Neutral Close-Up Macro** footage.
- **Pool Floors:** Short `≥ 6–8` distinct 1080p/4K clips + `3–5` photos · Long `≥ 40–55` clips + `15–20` photos + `8–12` coded models. **Cap `≤ 2` uses per asset**, zero overlapping clip timestamps.
- **Anti-Repeat Cooldown:** Enforce cooldown across episodes AND prevent cross-channel meme/music recycling (no pasting static 3D emojis in the top-right corner like watermarks!).

### 7. Single-Model Natural `1.00×` Voice & Genre-Matched Clean Audio Mix
- **Single Source of Truth for Voice (overrides legacy V10.1 VieNeu-only notes):** Primary engine for **ALL 10 channels (Shorts & Long)** is **`gemini-3.1-flash-tts-preview`** (`--mode paragraph`, unique channel voice in `v9_channel_identities.json`).
- **Strict Single-Model-Per-Episode Lock:** NEVER mix `gemini-3.1` and `gemini-2.5` (or Gemini + VieNeu) inside the same video! If primary API is exhausted, either retry/rotate keys or synthesize **100% of the episode** on the fallback (`VieNeu-TTS v3 Turbo` `T=0.52`, `1.00×`).
- **HARD BAN `atempo < 0.95`:** Pace **Shorts `4.10–4.75 w/s`**, **Long `4.00–4.65 w/s`**. Preserve natural micro-breaths (`0.12–0.25s`).
- **Audio Mix Law:** Master `-14.0 LUFS / -1.5 dBTP`, `0 aecho`. Match BGM genre strictly to channel mood (NEVER put slapstick cartoon chase music under serious disasters or high-energy EDM under calm *Kinfolk*), avoid pumping sidechain compression, and run **100% 0:00→end Ear Audit (`read_file`)** in Đợt 3/5 and Đợt 5/5.

### 8. Clean 1-Line Subtitles (Shorts) & Soft CC (Long)
- Shorts: strictly **1 line (`4–8` words, `≤ 34 chars`)**, crisp white text without bordered boxes (upgrading to word-level Kinetic Highlight in V12 Đợt 2 via `faster-whisper`).
- Long: clean **Soft CC** (`phu_de_vi.srt`), never burned into MP4.

### 9. Bulletproof 3-Tier YouTube Copyright Shield (`copyright_audit_v10.py`)
- Tier 1 (`CC0 / PD / Pexels / Unsplash / Pixabay Non-ContentID / YouTube Audio Library No-Attr / Original`) preferred.
- Tier 2 (`CC BY / CC BY-SA`) requires real author name + exact direct URL + matching credit line in `noi_dung_dang_vi.txt`.
- Tier 3 (`CC BY-NC`, `CC BY-ND`, `Getty/Shutterstock/Alamy/iStock`, `Editorial Only`, `Fair Use`, commercial music, watermarks) = **INSTANT HARD FAIL**.

### 10. Strict Market-Calibrated QA Scoring (Kills Fake `9.8/10` Inflation!)
- **STOP self-grading `9.7–9.9/10`!** Use strict YouTube market calibration in `BAI_HOC_KENH.md`:
  - `< 7.5` = Reject & rebuild · `8.0` = Publishable standard · `8.5` = Strong · `9.0+` = Rare standout.
- Every post-episode self-review MUST list **at least 3 concrete, actionable flaws** (with exact timestamps/frames) to feed the self-learning loop.

### 11. Zero-Tolerance Honesty (`PART H`) & Track Compliance (`PART T`)
- Never claim Visual QA PASS or Audio PASS without inspecting actual frames/audio via `read_file` in the current session (`CHUA_KIEM` / `CHUA_NGHE` otherwise). Never fabricate data, prices, reviews, or citations.
- **YPP (`KH, LS, SH, TC, TT, TN, QL`):** YouTube-only.
- **AFF (`MB, LK, SA`):** `BUILD_AUDIENCE` (`links_enabled=false`) — zero affiliate links, zero shopping cart/CTA, zero disclosure line until owner unlocks monetization.

### 12. Balanced 5-Stage Production Gate (`20%/Stage`) & Storage Safety
- NEVER collapse the 5 stages into 1 pass. Stop cleanly at the end of each stage for owner inspection.
- Never delete production content without explicit owner consent. Never publish autonomously. Respect FAT32 `< 4 GB/file` limit.
