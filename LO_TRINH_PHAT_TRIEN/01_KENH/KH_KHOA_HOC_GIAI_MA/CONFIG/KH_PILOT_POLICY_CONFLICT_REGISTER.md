# KH PILOT — POLICY CONFLICT REGISTER & DECISION RECORD

> Branch: `ai-overhaul/kh-pilot-v1`
> Status: open decisions; existing production configuration is preserved.
> Rule: no conflict is resolved by silently overwriting an existing channel profile.

## A. Current KH baseline

- Channel: KH — Khoa Học Giải Mã
- SDK family: SCIENCE_TECH
- Current configured Gemini voice: `Orus`
- Current VieNeu fallback: `Hải Đăng`
- Current voice persona: young male science storyteller, conversational, clear, energetic, natural pauses.
- Existing channel GEMINI instructions describe a science/engineering explainer identity with real-life examples, macro footage, and explanatory cutaways.

## B. Conflicts requiring owner/product decisions

| ID | Conflict | Existing evidence | Safe interim behavior | Decision needed |
|---|---|---|---|---|
| KH-POL-01 | Two-voice constitution vs ten per-channel voice IDs | V12 says Aoede/Puck; KH profile says Orus; other nine profiles also use distinct IDs | Preserve Orus and the current fallback; do not regenerate voice config | Choose a two-voice system, ten identities, or hybrid persona-to-engine mapping after listening tests |
| KH-POL-02 | Footage/model ratio | V12 §0.1 says 70–80/20–30; V12 §5 says 55–60/35–40; generated KH GEMINI repeats 55–60/35–40 | Treat ratios as non-binding until one canonical rule is selected; prioritize story clarity and factual visual accuracy | Select one measured target or replace fixed ratio with scene-purpose guidance |
| KH-POL-03 | ImageGen / pure-code contradiction | design tokens declare pure-code and forbid AI images in video, while V8 animated story describes ImageGen + 2.5D | Do not add new AI-generated image assets to video pipeline under this pilot | Decide allowed image-generation use cases and licensing/consistency requirements |
| KH-POL-04 | Shorts word-count boundaries | V3 says 205–235; linter warns >245 and fails >265; older design-token guidance differs | Use duration and read-aloud test as primary; report word count as advisory | Set ranges by measured KH delivery speed and actual pause duration |
| KH-POL-05 | Visual effect quotas | Generated KH GEMINI mandates multiple memes, stickers, side-notes and other effects; V12 says zero clutter | No mandatory effect quotas; use only when they improve comprehension, emotion, or rhythm | Approve a channel-specific visual grammar and restrained effect vocabulary |
| KH-POL-06 | Generated instruction ownership | sync generator derives files from older config and legacy identities; generated files carry stale directives | Do not run sync scripts; edit only new branch-owned design artifacts until generator is redesigned | Define canonical source set and safe regeneration contract |

## C. Non-negotiable interim decisions for the KH pilot

1. Preserve current KH channel profile and voice configuration.
2. Preserve production assets, learning history, and episode data.
3. Keep technical QA requirements for factual accuracy, copyright, safety, rendering integrity, and delivery.
4. Treat visual percentages, effect quotas, and word counts as guidance pending evidence, not as universal truth.
5. Do not label a script viral or predict views from a scorecard.
6. Keep channel identity distinct from the shared production engine.

## D. Voice evaluation protocol

Before changing any voice ID:

1. Prepare the same 20–30 second Vietnamese sample for each candidate.
2. Include proper nouns, numbers, technical terms, a question, an emotional turn, and a natural pause.
3. Evaluate Vietnamese pronunciation, timbre stability, pacing, expressiveness, fatigue, and channel fit.
4. Compare Orus against Puck and Aoede using actual audio, not voice-name assumptions.
5. Keep the selected voice and full-episode fallback consistent within each episode.
6. Record the owner decision before changing `channel_profile.json`, voice references, or generated instructions.

## E. Exit criteria

This register can be closed only when each conflict has:
- A selected canonical source.
- An explicit owner decision where identity or creative preference is involved.
- A documented migration path for generated files.
- A regression check proving the old conflicting instruction no longer reappears.
