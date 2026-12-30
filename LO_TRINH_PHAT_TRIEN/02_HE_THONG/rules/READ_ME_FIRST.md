# READ ME FIRST — AI ROUTING GUIDE (V12.0 · 2026-12-20)

Single source of truth: `02_HE_THONG/`.
- **Active Content Cadence (Owner Directive 2026-12-20 — 2-Week Rolling Sprint `20/12/2026 – 02/01/2027`):** Replaced the diluted 500-video static roadmaps with a sharp **2-Week Rolling Sprint (`10 channels × 8 episodes = 80 episodes`: `6 Shorts + 2 Longs / channel`)** grounded in live Vietnamese trends, seasonal events, and verifiable facts (`02_HE_THONG/roadmap_2tuan/<NN>_<CODE>_2TUAN.json`). Current sprint progress: `24/80` (historical completed before sprint: `206` in `02_HE_THONG/roadmap/*_500.json`).
- **Active Format (V12.0 across ALL 10 channels · Shorts & Long):** **Tri-Layer Hybrid Explainer Cinema (`V12_MASTER_CONSTITUTION.md` + `V10_3_HYBRID_EXPLAINER_STANDARD.md`)** × **Real Competitor Benchmarking (Đợt 1/5)** × **Natural `1.00×` Expressive Single-Model Voice (`gemini-3.1-flash-tts-preview --mode paragraph`, HARD BAN `atempo < 0.95`)** × **Word-level alignment via `faster-whisper large-v3-turbo`** × **3-Layer Soundscape (`soundscape_mixer_v3.py`)** × **Anti-Repetition Vietnam-First HD Media (`media_curator_v10.py`)** × **3-Tier Copyright Shield (`copyright_audit_v10.py`)** × **5 Equal-Load Stages (`20%/stage`)** × **Viewer-POV Self-Learning (`self_learning_engine.py`)**.
- **YouTube Partner track (YouTube only):** KH, LS, SH, TC, TT, TN, QL.
- **Affiliate track (BUILD-AUDIENCE phase — no links/cart/disclosure):** LK, SA, MB.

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
