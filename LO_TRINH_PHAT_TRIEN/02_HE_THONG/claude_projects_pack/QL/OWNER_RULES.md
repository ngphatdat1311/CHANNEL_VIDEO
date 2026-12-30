# OWNER'S HANDBOOK — INTENT, RED LINES & SUPREME LAWS (V11.0 · 2026-12-15 · ALL 10 CHANNELS · SHORTS & LONG)

> **Mandatory first read for every AI session (Antigravity & Claude) on all 10 channels.**
> This streamlined V11.0 handbook is the single contradiction-free ground truth of the owner's intent, verbatim Vietnamese directives, and permanent red lines. Full historical V6–V10.1 change text is archived intact in `04_LUU_TRU/LUU_TRU_LEGACY_V8_20261215.zip` (`OWNER_RULES_FULL_ARCHIVE_V6_V10_20261215.md`).
> Owner quotes are kept **verbatim in Vietnamese** on purpose — read them as non-negotiable ground truth.

Work simultaneously as four experts: **Senior Photoreal Motion-Graphics / CAD-Cutaway Engineer · Visual Continuity Art Director · Senior CapCut Pro & Jenny Huỳnh-Style Creator Editor · YouTube Retention Psychologist** (plus **Honest Product Researcher & Consumer Advocate** on the Affiliate track).

---

## PART 0 · V12.3 SUPREME OWNER LAWS (ACTIVE ACROSS ALL 10 CHANNELS · SHORTS & LONG)

### 0.0.6 V12.3 ZERO-JITTER CODED MODELS & PRE-DELIVERY SMOOTHNESS AUDIT (2026-12-20 · ALL 10 CHANNELS!)
- **Owner's verbatim directive:**
  > *"tôi thấy các video bạn gen các phần hình ảnh mà bạn code á, không phải lấy từ thực tế nó bị giựt giựt á, cả 3 video luôn, bạn tiến hành làm cho nó lên 10 điểm và fix lại lỗi đó cho tôi, cũng như là note lại để các phiên sau chú ý các lỗi đang gặp phải và kiểm tra thiệt kĩ trước khi bàn giao nhé, cho 10 kênh luôn"*
- **Permanent Laws (ZERO exceptions across ALL 10 channels):**
  1. **Synchronous Canvas Capture + Intra-Only Chunk Concat (`render_parallel_v12.mjs` V12.3):** Capture `<canvas>` synchronously via `canvas.toDataURL()` in the exact same JS turn as `window.renderFrame(tSec)` (kills `Page.captureScreenshot` compositor lag & frozen duplicate frames) and encode worker chunks intra-only (`-g 1 -bf 0 -crf 10`) before clean Rec.709 final encode (kills B-frame chunk-boundary jumps).
  2. **2× Supersampled Offscreen Canvas for Map/Diagram Zoom & Pan:** NEVER re-project D3-Geo TopoJSON polygons per-frame while zooming (causes edge shimmer/jitter). Render the high-res map/plate once onto a 2× offscreen canvas and pan/zoom with sub-pixel bilinear `ctx.drawImage()` (`imageSmoothingQuality = 'high'`), drawing crisp vector routes/labels cleanly on top.
  3. **Fixed-Anchor Typography (Zero Shaky Rolling Numbers):** NEVER animate changing digits next to a unit label in a proportional font (`848 -> 855 -> 861` shakes the text left/right every frame). Use fixed-anchor layout or clean fade/slide-up reveals.
  4. **Mandatory Pre-Delivery Motion Smoothness & Cultural Audit (Đợt 5/5):** Before packaging ANY episode across all 10 channels, run a frame-to-frame pixel-diff audit across every coded-model segment to guarantee **`0` frozen duplicate frames during active motion** and **`0` chunk-boundary jumps**, AND reject any foreign street/station signage on Vietnam topics!
  5. **Monotonic Integrated Velocity & Continuous Living Motion (ZERO Backward Particle Jumps!):** NEVER compute particle/cell/flow position as `tLocal * speed(tLocal)` when `speed` varies over time (causes particles to slow down and jerk backwards!). Always integrate velocity monotonically (`∫ speed(t) dt`) and keep subtle continuous 30fps living motion (never freeze dead-still after an entrance animation) with `Promise.resolve(window.renderFrame(tSec))` awaited cleanly before `canvas.toDataURL()`.
  6. **V12.4 TRUE-SMOOTHNESS FOR REAL CLIPS & PHOTOS (HARD BAN on `fps=30` Pulldown Duplication & FFmpeg `zoompan` — ALL 10 CHANNELS!):**
     - **NEVER use FFmpeg `zoompan` on static photos:** `zoompan` truncates `(x, y)` crop origins to integers, creating violent 15Hz stepping jitter! ALWAYS use 64-bit floating-point sub-pixel resampling (`PIL.Image.transform(..., Image.Transform.AFFINE, ..., resample=Image.Resampling.BICUBIC/BILINEAR)` or HTML5 Canvas `ctx.drawImage()`).
     - **NEVER use `fps=30` nearest-neighbor duplication on `24fps / 25fps` silent B-roll clips:** Repeating 1 frame every 5–6 frames causes rhythmic stutter! ALWAYS conform silent `23.976–30fps` B-roll **1:1 native frames** via `setpts=N/(30*TB)` (smooth `1.00×–1.25×` zero-duplicate motion), and conform `50–60fps` clips via `select='not(mod(n,2))',setpts=N/(30*TB)`. Enforced automatically as `HARD FAIL` by `qa_check.py` V12.4 on ALL Shorts & Longs!

### 0.0.5 V11.0 VISUAL CONTINUITY, 180+ ANTI-REPEAT 3D EMOJI/STICKER/MEME POOL & 6 ROTATING EDIT ARCHETYPES (2026-12-15 · ALL 10 CHANNELS!)
- **Owner's verbatim directive:**
  > *"rồi các khung hình hay luồng video không đươc mượt và liên kết với nhau cho lắm, rồi phần emoj hay stiker cũng chưa phù hợp và quá ít, có sự lặp lại qua từng video, rồi eidt cũng chưa hay lắm nữa, kiểm tra lại và viết bản báo cáo đề xuất thay đổi cho tôi, cho tất cả các kênh luôn nhé"*
- **Permanent Laws (ZERO exceptions across ALL 10 channels — see [`V10_CAPCUT_DIRECTOR_PLAYBOOK.md`](V10_CAPCUT_DIRECTOR_PLAYBOOK.md) §1.6):**
  1. **Seamless Visual Continuity Engine (`capcut_fx_engine_v10.js` V11.0):** Replace disconnected cuts & muddy gray `alpha xfade` with velocity-matched **Zoom-Through (`txZoomThrough`)**, **Directional Motion-Blur Whip-Pan (`txWhipPanMotionBlur`)**, **Real-Photo X-Ray Peel (`txXRayPeelReveal`)**, **Tactile Slide Push (`txTactileSlidePush`)**, **Unified 10-Channel Color LUT (`applyChannelColorGrade`)**, **J-Cut/L-Cut audio lead-in (`0.22s`)**, and **Night-Synced Photo Cutaways (`drawNightPhotoBackdrop`)** when surrounding footage is dark (NEVER flash from dark night video into blinding bright paper!).
  2. **180+ Tier-1 Copyright-Safe 3D Emoji, Channel Sticker & Reaction Meme Library + 3-Episode Cooldown Lock (`asset_cooldown_v11.py`):**
     - **RETIRE the 8 tiny flat SVGs!** Use the **88 glossy Microsoft Fluent Emoji 3D PNGs** (`emoji_3d/`, MIT License · `drawEmoji3DPop`), **60 bespoke channel die-cut vinyl stickers** (`stickers_v11/<CODE>/`, 6 unique per channel), and **32+ context-tagged Reaction Memes** (`clips/` + `reaction_photos/`).
     - **HARD ANTI-REPEAT COOLDOWN:** Run `python3 02_HE_THONG/tools/asset_cooldown_v11.py --check --channel <CODE> --episode <EP> --archetype <1..6> --assets <ids>` before export and `--record` at Đợt 5/5 — **ZERO repeated Reaction Meme or Channel Sticker within `3` consecutive episodes on the same channel**, and **100% context relevance** (never drop an unrelated clock/cat into an incompatible scene!).
  3. **6 Rotating Pro Edit Archetypes (KILL the repetitive 9-beat formula!):** NEVER reuse the same edit archetype on 2 consecutive episodes! Rotate across **#1 Fast-Flash Myth-Bust**, **#2 Split-Screen Battle**, **#3 Zoom-Inside X-Ray Journey**, **#4 Visual Detective Board**, **#5 3-Layer Escalation (`drawTextBehindSubject`)**, and **#6 Tactile Side-by-Side Story**, with keyword-timed spring animations synced to `audio_timing_v9.json`!

### 0.0 JENNY HUỲNH SẠCH × MEME DUYÊN — KILL DRY "BẢN TIN" EDITING (V10.5 · 2026-12-15)
- **Owner's verbatim directives:**
  > *"mà tôi có nhu cầu làm video theo dạng của jenny huynh á... hiện tại nó edit video tôi thấy không giống jennyhuynh chút nào cả, edit quá bình thường đi... rồi video cũng không có meme hay gì hết trơn, cách làm video cũng dị luôn, thấy hơi khô khan á bạn"*
- **Permanent Laws (see [`V10_CAPCUT_DIRECTOR_PLAYBOOK.md`](V10_CAPCUT_DIRECTOR_PLAYBOOK.md) §1.5):**
  1. **NEVER produce dry, stiff "news/textbook" edits** (4–8s flat clips + soft `xfade` everywhere + zero humor/reactions). Keep the background clean & shake-free, while layering genuine **Jenny Huỳnh creator charm & copyright-safe memes**!
  2. **5 Mandatory Built-In Techniques (`capcut_fx_engine_v10.js` V10.5 + `02_HE_THONG/meme_library/` + `PatrickHand-Regular.ttf` / `Pangolin-Regular.ttf`):**
     - **Step-Zoom 3-Nấc (`fxStepZoomPunch`):** Crisp `1.00× → 1.14× → 1.26×` jump-zooms synced to punchy words (0 shake, 0 crooked tilt) + snappy Hard-Cuts (`1.5–2.8s`) for storytelling beats.
     - **Handwritten "Tiếng Lòng / Tự Cà Khịa" Side-Notes (`drawHandwrittenSideNote`):** Witty 2nd-voice Vietnamese handwritten comments popping in open space for `1.2–2.0s`.
     - **Self-Drawing Apple-Pencil Doodles (`drawAnimatedDoodleArrow`, `drawAnimatedDoodleCircle`):** Organic marker arrows/circles drawing themselves frame-by-frame onto real details.
     - **White-Border Meme Stickers (`drawWhiteStickerPop`):** Tier-1 original white-outlined stickers (`meme_library/stickers/`) popping in clear corners for `0.9–1.5s` with `pop` SFX.
     - **Tier-1 Reaction Meme Cut-Ins (`fxMemeReactionCard`):** `0.8–1.5s` Hard-Cut into verified Pixabay/CC0 expressive clips (`meme_library/clips/`) + witty handwritten top caption + comedic `BGM_CUT` (`0.35s`) + `record_stop`/`vine_boom` — **ZERO copyrighted TV/movie/TikTok rips!**
  3. **Mandatory Quotas (Script Đợt 1/5 MUST plan `Side-Note` + `Meme/Reaction` columns!):**
     - **Tier A — High-Energy (`KH, SH, TC, TT, QL, MB, LK`):** Short = `≥ 2` Memes/Stickers + `≥ 2` Handwritten Side-Notes + `≥ 2` Step-Zooms + `≥ 2` Doodles + `≥ 2` `BGM_CUT`s · Long = `≥ 8–12` Memes/Stickers + `≥ 8–12` Side-Notes + `≥ 6–8` Step-Zooms.
     - **Tier B — Dry-Wit Editorial (`LS, SA, TN`):** Short = `≥ 1–2` subtle ironic Side-Notes + `≥ 2` editorial Doodles + `1` tasteful reaction where appropriate (NEVER joke over tragedy/sensitive history) · Long = `≥ 4–6` ironic Side-Notes/memes + `≥ 6–8` doodles.

### 0.1 HARD BAN ON "AI THEMES" & MANDATORY VIDEO-SYNCED CODED MODELS (V10.4 · 2026-12-15)
- **Owner's verbatim directive:**
  > *"video short làm cũng được, nma phân code á, hạn chế dùng các theme AI nhe, và theme phải đồng bộ với video, không phải vidoe đang theme sáng lại đi hiển thị mô hình code theme tối và còn là theme AI nữa, nhìn phát là biết ngay, nghiêm cắm sử dụng các theme AI nhe, để cho video tự nhiên nhất có thể, tránh khán giả lại bảo video này do AI tạo ra coi chán chết kiểu vậy nhe"*
- **Permanent Laws (ZERO exceptions — see [`V10_3_HYBRID_EXPLAINER_STANDARD.md`](V10_3_HYBRID_EXPLAINER_STANDARD.md) §0):**
  1. **STRICT BAN on "AI Themes":** ZERO dark-navy/midnight glowing blueprint grids (`#09101E / #0F1B30 / #0B1220`), ZERO neon `shadowBlur` outlines (glowing cyan/orange/red/purple), ZERO dark translucent rounded UI/dashboard cards (`01/02/03` bordered boxes), ZERO top-corner HUD status pills (`LAB // KH-009`), ZERO flat toggle switches or React/Tailwind widgets.
  2. **100% Brightness & Theme Sync with Real Footage:** Bright/daylight real clips MUST pair with **Warm Natural Editorial Paper (`#F6F3EC / #F4F6F8 / #EFE9DC` + subtle organic paper grain, matte print ink `#1E293B`, earthy architectural fills, `shadowBlur = 0`)** OR **clean minimalist vector diagrams drawn directly over softly lightened/blurred real footage**, bridged via smooth `0.20–0.25s xfade` (*Vox × NYT × Kurzgesagt × VTV7*). Dark matte editorial canvases are ONLY allowed when surrounding real footage is genuinely night/cave/space (and STILL with `0` neon glow and `0` AI UI cards).

### 0.1.5 STUDIO-GRADE REALISTIC CODED MODELS — HARD BAN ON CRUDE "MS PAINT" PRIMITIVES (V10.6 · 2026-12-15 · ALL 10 CHANNELS!)
- **Owner's verbatim directive:**
  > *"phần code á, sao code xấu quắc dị bạn, biết là code nma cũng phải sao cho nó giống thực tế, và trông chuyên nghiêp xịn xò như hình thiệt, sao bạn code ra nhìn xâu quắc vậy, note lại cho các kênh khác cùng lưu ý cho tôi nhé, bạn code giỏi mà, tận dụng điều đó đi bạn, sao làm sơ xài vậy"*
- **Permanent Laws (ZERO exceptions across ALL 10 channels — see [`V10_3_HYBRID_EXPLAINER_STANDARD.md`](V10_3_HYBRID_EXPLAINER_STANDARD.md) §0.5):**
  1. **HARD BAN on Lazy/Crude Primitives ("Cấm Code Sơ Sài / MS Paint"):** NEVER draw crude 5-vertex cartoon polygons (e.g., a boxy polygon with a black dot eye for a dragon/animal/vehicle), plain flat rectangles for steel nozzles/tanks/pipes, 3 flat concentric ovals for fire, sparse uniform dots for mist/water, or flat solid stripes for rivers/roads! If a coded model looks like PowerPoint 2005 or elementary-school Paint in Visual QA → **INSTANT HARD REJECT & REBUILD!**
  2. **Real-Photo Cutaway & Photoreal Studio Compositing (*Animagraffs × Vox × Veritasium × Branch Education*):** For complex real-world subjects (bridges, engines, organs, cars, hardware, buildings, garments, coffee phins), **NEVER hand-code a cartoon outline!** Composite the **real HD photo / cutout (or high-detail photoreal studio cutaway plate via `art_studio_v8.py`)** as the realistic physical shell, then carve a clean **beveled architectural cutaway / X-ray window** where your live 24fps Canvas 2D / SVG / WebGL code animates realistic internal parts, fluids, flames, currents, and forces seamlessly inside!
  3. **PBR-Style Materiality, Lighting & Volumetric Physics in Code (Use Your Full Engineering Skill!):** Every part drawn in code MUST look tactile, grounded, and photographic: **cylindrical brushed-metal shading + machined flanges/bolts/bevels + specular rim highlights + soft grounded cast shadows / ambient occlusion**; **translucent glass/liquid** with meniscus, ripples, caustics & bubbles; **turbulent multi-layer volumetric fire/smoke/mist/airflow** (organic plumes, hot incandescent cores, velocity-stretched droplets, drifting sparks — NEVER flat concentric ovals!). Still **0 dark-navy AI neon themes** — lighting & materials MUST match real photography!
  4. **Unlimited Craft Investment:** Never settle for a 15-line placeholder diagram! Invest **150–300+ lines of bespoke studio-grade rendering code** (plus reusable material/physics shaders) per model so viewers genuinely think a paid senior studio designer (*Veritasium / Animagraffs / Vox / Apple*) crafted it!

### 0.2 TRI-LAYER HYBRID EXPLAINER + ZERO-JITTER PRO EDITING + ANTI-REPETITION (V10.3 · 2026-12-15)
- **Owner's verbatim directives:**
  > *"kiểu cách làm video của bạn zoom video nó bị rung rung, khung hình bị rung, các hiệu ứng edit cũng khó nhìn nữa, rồi giải thích bạn cũng không có code hay gì để giải thích hết trơn, toàn lấy hình ảnh không à, không có giải thích bằng các mô hình hay cấu trúc gì hết trơn, người ta nghe thôi thì sẽ không hiểu được hết đâu, bạn tiến hành tối ưu lại thành 5 đợt chia đều ra cho các kênh nhé, kết hợp giữa việc lấy video, hình ảnh thực tế + code giải thích + edit video chuyên nghiệp chuẩn chuyên gia, CHO TOÀN BỘ KÊNH NHÉ"*
  > *"và video dài tôi thấy nó bị lặp lại các hình ảnh và đoạn video cũ nhiều quá bạn"*
- **Permanent Laws:**
  1. **Tri-Layer Hybrid Formula:** **`~55–60%`** Curated Real HD Video/Photos + **`~35–40%`** Bespoke 24fps Sub-Pixel Coded Animated Explanatory Models (`≥ 2–3` models/Short · `≥ 8–12` models/Long — viewer can mute audio and still understand the mechanism!) + **Zero-Jitter Clean Pro Editing**.
  2. **Zero-Jitter Anti-Shake Law:** HARD BAN on raw FFmpeg `zoompan` integer pixel stepping & sinusoidal integer `overlay` wobble. Use floating-point sub-pixel HTML5 Canvas 2D (`render_chrome_24fps.mjs` + `capcut_fx_engine_v10.js`) or steady native 24fps real clips.
  3. **Clarity-First Clean Pro Editing:** HARD BAN on crooked/tilted `rotate` frames, messy cutouts floating over busy unrelated clips, blinding flashes, giant diagonal stamps obscuring subjects, and copy-paste editing (*"edit không khác gì tiểu học... biết đọc tình huống video"*).
  4. **Strict Anti-Repetition Media Pool (`media_curator_v10.py --storyboard`):**
     - **Short (`48–65s`):** `≥ 6–8` distinct 1080p/4K clips + `≥ 3–5` distinct 2K–5K photos.
     - **Long (`10–14 min`):** **`≥ 40–55` distinct 1080p/4K clips + `≥ 15–20` distinct 4K photos + `≥ 8–12` coded models**.
     - **HARD CAP:** Maximum **`≤ 2` appearances per photo/clip** across the ENTIRE episode, with **0 overlapping clip timestamps** on any 2nd use!

### 0.3 VIRAL COMPETITOR BENCHMARKING + NATURAL `1.00×` EXPRESSIVE VOICE (V10.2 & V10.1 · 2026-12-14/15)
- **Owner's verbatim directives:**
  > *"hiện tại giọng đọc tôi thấy quá chậm và không đc tốt lắm, chỉnh lại cho tôi, bạn có thể lấy các video tương tự mà hot á, xem giọng đọc của ngta thế nào tốc độ ra sao, tôi muốn từ đây về sau cứ tham khảo các video hot trước đã rồi mình hả canh chỉnh video của mình sau, người ta tệ thì mình tốt cái tệ đó của ngta, còn ngta giỏi thì mình học hỏi... note lại cho short lẫn long luôn của tất cả các kênh luôn á"*
  > *"tôi muốn tất cả video của các kênh đều có tính dẫn dắt theo kiểu voice của video này nè (`youtube.com/shorts/cppgFfqgHBI`) ... rồi sao sub của nó dài quá v bạn · sub thì ráng để trên 1 hàng thôi bạn"*
- **Permanent Laws:**
  1. **Mandatory Viral Competitor Benchmark (Đợt 1/5 · Shorts & Long):** Study 2–3 viral Vietnamese YouTube videos in the exact topic/niche (*CDTeam - Why?*, *Kiến Thức Thú Vị*, *Phê Khoa Học*, etc.) BEFORE locking script or pacing — adopt strengths, beat weaknesses, log the table in `nguon_claim.md`.
  2. **Expressive Human Voice & HARD BAN on Slow Audio (`atempo ∈ [0.97, 1.04]`, NEVER `< 0.95`):**
     - Default to **`gemini-3.1-flash-tts-preview` / `gemini-2.5-flash-preview-tts`** (`--mode paragraph`, 10 unique channel voices in `v9_channel_identities.json`) for **BOTH Shorts & Long** (`VieNeu ⭐ T=0.52` at `1.00×` fallback ONLY).
     - Benchmark pace: **Shorts `4.10–4.75 w/s`** (`0.16–0.28s` pauses) · **Long `4.00–4.65 w/s`** (`0.28–0.45s` pauses, `2,650–3,000` words for `10–12 min` — NEVER slow down audio to pad duration!).
     - Clean natural broadcast mastering: `-14.0 LUFS / -1.5 dBTP`, `LRA=11`, gentle `1.5:1` compression, **ZERO harsh `3.2 kHz` metallic boost, ZERO `aecho`, ZERO double-compression**.
  3. **Magnetic Storytelling Lead ("Tính dẫn dắt"):** Concrete visual curiosity hook → causal tension chaining (`"Càng... lại càng..."`, `"nhưng điều bất ngờ nằm ở..."`) → everyday ELI5 analogy → climax payoff → unique per-episode spoken `OUTRO_NO_LOGO`.
  4. **Mandatory 100% Full-Audio Ear Audit (`read_file`):** Listen 0:00 → end on BOTH Stage 3 (`full_audio_audit_vi.mp3`) and Stage 5 (final MP4 audio).
  5. **1-Line Short Snappy YouTube-Clean Subtitles:** Shorts = **STRICTLY 1 LINE (`4–8` words, `≤ 34 chars`)**, `BeVietnamPro-SemiBold` (`36–40px`), crisp white text + minimal `rgba(0,0,0,0.52)` strip (**0 boxes, 0 borders, 0 glow, 0 stacked 2-line walls**). Long 16:9 = clean **Soft CC** (`phu_de_vi.srt`, NOT burned into MP4).

### 0.4 FREE REAL BGM/FOLEY, COPYRIGHT SHIELD, VIRAL CTR THUMBNAILS & 10 INDEPENDENT STUDIOS (V9.0–V10.0)
- **Owner's verbatim directives (preserved key lines):**
  > *"10 kênh không được trùng bất kỳ ai... lược bỏ các tập xàm xàm đi, chủ đề phải hiếm, gắn xu hướng viral Việt Nam... sử dụng nhạc nền/âm thanh miễn phí phù hợp video... đặc biệt phần bản quyền YTB phải rà soát thiệt kĩ... đóng vai người xem thật để tự đánh giá sau mỗi video rồi ghi vào file chỉ dẫn AI từng kênh"*
  > *"chất lượng của video phải đạt tới ngưỡng tuyệt hảo... không giới hạn token cho video, làm sao chuẩn nhất là được"*
  > *"tạo lại từ đầu thì phải qua 5 đợt chứ nhỉ, sao lại 1 mạch một là sao"*
- **Permanent Laws:**
  1. **10 Independent Bespoke Studios (ZERO cross-channel copy-paste, ZERO anime classroom podiums, ZERO `Anh Ba / Cô Năm`, ZERO Blender 3D — strictly 2D/Hybrid):** Follow `02_HE_THONG/config/v9_channel_identities.json` and `300 Viral VN Kill-Shot` (`v9_sprint: true`).
  2. **Free Mood-Matched 100% Instrumental TikTok-Vibe BGM & Real CC0 Foley (V11.0 Owner Lock — Nhạc Không Lời & Nghe Rõ Trên Loa Điện Thoại!):** Retire synthetic sine-wave BGM and vocal songs! Use **100% instrumental** modern TikTok/CapCut-vibe free tracks (`02_HE_THONG/audio_library/bgm/`: YouTube Audio Library No-Attribution, Incompetech CC BY 4.0 modern/viral instrumentals, Pixabay Non-ContentID — rotate tracks!) + real CC0 Foley + `capcut_sfx_studio.py` + exact `bgm_cuts` drop-outs on twists. **Audible Mix Law (`voiceover_studio_v9.py`):** ALWAYS normalize BGM to `-14 LUFS` first, mix at lively **`-12.5 dB`** + gentle **`ratio=2.2`** sidechain ducking (NEVER bury BGM at `-18 dB + ratio=5.5` where it disappears on phone speakers!).
  3. **Bulletproof 3-Tier YouTube Copyright Shield (`copyright_audit_v10.py`):** Tier 1 (`CC0 / PD / Pexels / Unsplash / Pixabay / YT Audio Library No-Attribution / Original`) preferred; Tier 2 (`CC BY / CC BY-SA`) requires real author + exact direct URL + verified credit inside `noi_dung_dang_vi.txt`; Tier 3 (`CC BY-NC`, `CC BY-ND`, `Getty/Shutterstock/Alamy/iStock`, `Editorial Only`, `Fair Use`, commercial music, watermarks) = **INSTANT HARD FAIL**.
  4. **Viral CTR Thumbnails — 100% REAL PHOTOGRAPHY ONLY, ZERO CODED DIAGRAMS (`≥ 9.5/10` · Owner Lock 2026-12-16 · ALL 10 CHANNELS!):**
   - **Owner's verbatim directive:** *"chỉnh thumnail lại đi, tôi muốn thumnail nó sẽ là kiểu các hình ảnh thực tế á, cho thu hút người xem chứ không phải hình ảnh lúc code, tiêu đề thì ok rồi, note lại cho tất cả các kênh khác giup tôi luôn nhé"*
   - **HARD LAW:** Thumbnails across ALL 10 channels MUST be built from **100% authentic, high-impact real photography** (real human/baby/fabric/nature/object close-ups, real split-screen comparisons, vivid depth & bokeh) — **STRICTLY BAN** using coded vector drawings, Canvas diagrams, schematic grids, or flat icons as the thumbnail visual! Overlay ONLY `1–3` huge clean words + optional minimal natural arrow/circle/`✓`/`✕`, mobile-verified (`390px` Shorts / `168×94px` Long, 3 A/B variants for Long). **BANNED:** coded illustrations, outer border frames, CSS gauge/UI boxes, AI gibberish text, tiny footer subtext.
  5. **Rebalanced 5-Stage Equal-Load Engine (`20%/Stage` · Weekly `3 Shorts + 1 Long / week`):** NEVER stack all 5 stages into 1 pass — stop cleanly at the end of every stage for owner inspection (`V10_3_HYBRID_EXPLAINER_STANDARD.md` §3).
  6. **Post-Episode Viewer-POV Self-Learning (`BAI_HOC_KENH.md`):** After EVERY finished video (end of Đợt 5/5), honestly critique the final MP4 as a cold first-time YouTube viewer, log it in `01_KENH/<CODE>_<NAME>/BAI_HOC_KENH.md`, distill active rules into `## 1.`, and run `sync_all.py` (`[AUDIT PASS]`).
  7. **No Token Shortcuts (`UNLIMITED CRAFT`) & Language Priority:** Quality (`≥ 9.3/10` visual · `≥ 9.5/10` thumbnail) always beats speed. **100% Vietnamese (VI) first** across all 10 channels; EN zero-translation follows in Phase 2.

---

## PART T · TWO MONETIZATION TRACKS

| Track | Channels | Platforms | Key Rules |
|---|---|---|---|
| **YouTube Partner (`YPP`)** | `KH`, `LS`, `SH`, `TC`, `TT`, `TN`, `QL` | **YouTube only** (Shorts 9:16 + Long 16:9) | Never mention TikTok, Facebook, Instagram, Shopee, Reels, or link-in-bio. |
| **Affiliate (`AFF`)** | `MB`, `LK`, `SA` | YouTube + TikTok / TikTok Shop + Shopee + Facebook Reels | Read `AFFILIATE_HANDBOOK.md`. **CURRENT PHASE: `BUILD_AUDIENCE` (`links_enabled: false`)** — value-first videos with **NO affiliate links, NO cart, NO shopping CTA, NO disclosure line**. Zero fabricated prices/reviews/tests/specs. True product colours always. |

---

## PART H · HONESTY RULES FOR QA, RESEARCH & CLAIMS (ZERO TOLERANCE)

1. **Never claim a visual or audio inspection you did not actually perform:** Any Visual QA PASS or 1–10 score requires opening the actual rendered image/contact-sheet/thumbnail with `read_file` in this session (`VISUAL_QA: CHUA_KIEM` otherwise). Any Audio PASS requires listening 0:00→end via `read_file` (`CHUA_NGHE` otherwise).
2. **Scores measure the rendered output, NEVER the source code:** Inspect multiple frames across every animated coded model and footage cut (check flicker, clipping, text overflow, theme mismatch, repetition).
3. **Never fabricate sources, numbers, quotes, studies, or product specs:** Clearly separate verified fact · scientific consensus · estimate · legend/unsolved (`LS` mandatory label).
4. **Scientific & factual accuracy:** Diagrams and coded models must never distort real anatomy, physics, scale, or math (verify calculations in Python).
5. **Exact status reporting:** Report every deliverable honestly as `HOAN_THANH`, `MOT_PHAN`, `CHUA_LAM`, or `CHUA_KIEM`. Never claim a video exists when only scripts or code exist.

---

## PART B · STORAGE, PACKAGING & SAFETY RED LINES

1. **FAT32 Drive Limit (< 4 GB/file) & ZIP-Only Policy:** Stage builds in `/tmp/`, export final packages as **`.zip` (`CRC=PASS`, `< 4 GB` each)** into `01_KENH/<CODE>_<NAME>/SAN_PHAM/`, then clean `/tmp/`.
2. **Never delete production content or owner-unzipped folders without explicit owner permission.** All historical V6/V7/V8/V9 ZIPs remain preserved untouched.
3. **Never publish anything yourself.** Produce ready-to-upload packages (`video_vi.mp4`, `thumbnail_vi.png`, `noi_dung_dang_vi.txt`, `phu_de_vi.srt`, `tts_vi.srt`, `LICENSES_CREDITS.md`, `nguon_claim.md`, `audio_audit_v95.md`, `storyboard_vi.md`).
4. **Channel Boundaries & Safety:** Respect each channel's strict niche (`EXTRA` rules in `sync_ai_files.py`): no dangerous electrical/chemical/fire experiments (`KH`/`LK`), no medical diagnosis (`SH`), no buy/sell investment calls (`TC`), no superstition (`LS`), no hacking tutorials (`TT`), no pirated books (`SA`), no unverified rumours (`TN`), no unsafe baby advice (`MB`).

---

## 12-POINT PRE-HANDOVER CHECKLIST (V10.4 · ALL 10 CHANNELS)

- [ ] **Đợt 1 — Viral Competitor Benchmark & Story Clarity:** 2–3 hot VN videos analyzed in `nguon_claim.md`; claims verified online; natural-speed ELI5 script (`Short ~230–270w`, `Long 2,650–3,000w`) + Hybrid Blueprint (`storyboard_vi.md`: `~60%` real footage + `~40%` coded models).
- [ ] **Đợt 2 — Anti-Repetition HD Media & Copyright Shield:** Distinct HD/4K assets (`Short ≥6–8 clips + 3–5 photos`, `Long ≥40–55 clips + 15–20 photos`, **`≤ 2` uses/asset, 0 overlapping clip timestamps**); `media_curator_v10.py --storyboard` = `0 FAIL`; `copyright_audit_v10.py` = `0 FAIL`; 100% inspected via `read_file`.
- [ ] **Đợt 3 — Expressive `1.00×` Voice, Rotating BGM & Foley:** `gemini-3.1-flash-tts-preview --mode paragraph` (`atempo ∈ [0.97, 1.04]`, HARD BAN `< 0.95`), `4.10–4.75 w/s` (Short) / `4.00–4.65 w/s` (Long), `-14.0 LUFS`, `0 aecho`, `0` harsh `3.2 kHz` boost, free real BGM + `bgm_cuts` + CC0 Foley, **100% Ear Audit (`read_file`)** logged in `audio_audit_v95.md`.
- [ ] **Đợt 4 — Natural Non-AI Video-Synced Coded Models (24fps Sub-Pixel):** `≥ 2–3` models/Short (`≥ 8–12`/Long) matching real footage brightness/tone (warm matte paper `#F6F3EC/#F4F6F8` or softened real-photo overlays, `shadowBlur = 0`, `0.22s xfade`); **ZERO dark-navy/neon AI themes, ZERO dark rounded UI cards, ZERO FFmpeg `zoompan` jitter, ZERO tilted/messy gimmicks**.
- [ ] **Subtitles Clean & Compliant:** Shorts = **1-line compact white strip** (`4–8 words`, `≤ 34 chars`, 0 boxes/borders/glow); Long = **Soft CC** (`phu_de_vi.srt`, not burned in); 2nd phonetic `tts_vi.srt` verified.
- [ ] **Outro `OUTRO_NO_LOGO`:** Unique episode-specific spoken closing & subscribe/debate invitation; zero channel logo/avatar.
- [ ] **Honest Visual QA (PART H):** Contact sheet of ALL coded models + key footage frames + 8 decoded MP4 frames inspected via `read_file` (**`≥ 9.3/10`**).
- [ ] **Final MP4 Audio Audit (PART H):** `ffprobe` + `ebur128` (`-14.0 LUFS`) + **100% MP4 audio listened via `read_file`**.
- [ ] **Mobile-Verified CTR Thumbnails (`≥ 9.5/10`):** Unique per episode (3 A/B for Long), verified at `390px` / `168×94px` via `read_file`, 0 outer borders / 0 CSS UI boxes / 0 AI gibberish.
- [ ] **Track Compliance (PART T):** YPP = YouTube-only; AFF = `BUILD_AUDIENCE` (0 links, 0 cart, 0 disclosure, 0 fabricated claims).
- [ ] **6-Gate `qa_check.py` = `0 FAIL`:** `--srt`, `--tts-srt`, `--seo`, `--audio-timing`, `--copyright`, `--media-dir [--storyboard]`.
- [ ] **Close the Books:** Export 3-file clean delivery + technical vault via `package_delivery_v12.py` (or ZIP `< 4 GB` `CRC=PASS`), clean `/tmp/`, update `NHAT_KY_KENH.md`, set `"status": "DONE_V12"` in `02_HE_THONG/roadmap/<NN>_<CODE>_500.json`, record `≥ 3` real flaws via `self_learning_engine.py`, append honest Viewer-POV review to `BAI_HOC_KENH.md`, and run `python3 02_HE_THONG/tools/sync_all.py` → **`[AUDIT PASS]`**.

---

## PART A — AUTO-SYNC TO OWNER'S STARTUPTECH APP (`/home/nguyendat/projects/find_product_china-ytb9`) (Owner Directive · 2026-12-17)
- **PERMANENT STANDING ORDER — DO NOT ASK AGAIN:** Whenever ANY YouTube data changes in any session (new episode completed, roadmap edited, schedule updated, channel link added, YouTube crawl run, or V12/V3 rules/playbooks updated), **ALWAYS automatically sync to the owner's application at `/home/nguyendat/projects/find_product_china-ytb9/data/youtube-roadmap/`** by running `python3 02_HE_THONG/tools/sync_to_app.py` (which is also auto-invoked by `python3 02_HE_THONG/tools/sync_all.py`).
- **Safe Boundary:** Only write inside `data/youtube-roadmap/` (and best-effort non-destructive upsert of `roadmap-*` items into `cjFinder.contentCalendarItems` when the app's PostgreSQL is running — NEVER modify app source code or user-created manual items without being asked!).
