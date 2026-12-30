# CHANNEL_VIDEO AI SYSTEM OVERHAUL — IMPLEMENTATION PLAN V1

> Status: approved scope; implementation starts with KH pilot.
> Branch: `ai-overhaul/kh-pilot-v1`
> Base: `main` (main is not modified).
> Safety: no production assets, episode files, roadmaps, channel data, or local app mirrors are modified by this plan.

## 1. Objectives

1. Make AI instructions deterministic: one canonical policy, explicit precedence, generated-file ownership, and no silent reintroduction of retired rules.
2. Improve viewer-facing storytelling rather than optimizing only for checklist compliance.
3. Separate technical validation from editorial/story quality review.
4. Make self-learning evidence-based: hypotheses are not hard rules; outcomes are segmented by format and measured against suitable baselines.
5. Pilot changes on KH, validate against representative scripts and available episode data, then roll the proven system across LS, SH, LK, TC, TT, SA, TN, QL, and MB.

## 2. Verified baseline findings

- The V12 constitution specifies a two-voice system (Aoede/Puck), while all ten channel `CONFIG/channel_profile.json` files currently contain individual Gemini voice IDs: KH Orus, LS Charon, SH Aoede, LK Fenrir, TC Puck, TT Achird, SA Umbriel, TN Iapetus, QL Kore, MB Leda. This is a policy/configuration conflict, not proof that one option is better. Do not silently replace the ten existing profiles.
- The V12 constitution contains both a 70–80% real-footage / 20–30% model rule and a separate 55–60% / 35–40% hybrid rule. Generated channel GEMINI files also preserve older 55–60% rules.
- The global `GEMINI.md`, channel GEMINI files, V3 playbook, V12 constitution, `design_tokens.json`, and generated skills do not share one consistent precedence mechanism.
- `script_retention_lint_v3.py` is a heuristic lint tool. It can detect patterns and lengths but cannot establish narrative quality or viewer retention.
- `self_learning_engine.py` promotes repeated lessons to HARD_BLOCK and can mark lessons VERIFIED_FIXED after clean episodes. Some crawl-derived interpretations are hypotheses and need stronger evidence before becoming mandatory rules.
- Public crawler data does not substitute for YouTube Studio impressions, CTR, viewed-vs-swiped, and audience-retention data.

## 3. Policy architecture

### Canonical layers

1. **Owner Safety & Non-Negotiables** — safety, legal, copyright, YPP/AFF constraints, no publishing/deleting without owner approval.
2. **Global Production Constitution** — technical delivery requirements that are truly universal.
3. **Channel Identity Profile** — audience, editorial promise, voice persona, visual grammar, topic boundaries, and channel-specific sources.
4. **Format Playbooks** — Shorts and Long storytelling frameworks; guidance, not rigid scripts.
5. **Episode Brief** — topic, viewer promise, evidence, format, target audience, and intended emotional journey.
6. **Generated AI Instructions** — concise derived outputs; never an independent source of policy.

### Conflict rules

- Safety and explicit owner directives outrank all other documents.
- A channel profile outranks generic defaults for channel identity.
- Format playbooks may specialize storytelling but cannot override safety or channel identity.
- Generated files must be reproducible from declared source files and must not add legacy rules.
- Unresolved conflicts are marked `DECISION_REQUIRED`; automation must not choose silently.

## 4. Story Quality Gate

Keep the current linter for deterministic checks. Add a separate editorial scorecard with evidence and short written reasoning:

- Hook clarity and curiosity (0–5)
- Viewer relevance and specificity (0–5)
- Narrative progression / escalating stakes (0–5)
- Explanation clarity and factual integrity (0–5)
- Visual-story alignment (0–5)
- Payoff / ending satisfaction (0–5)
- Originality and channel fit (0–5)

A score is not a prediction of virality. Any score must cite script lines or storyboard beats. A high total cannot override factual, safety, or copyright failures. Reviewers must identify the weakest beat and propose a concrete rewrite.

## 5. Evidence-based learning lifecycle

Use the lifecycle:

`OBSERVED → HYPOTHESIS → EXPERIMENT → MEASURED → CONFIRMED`

- Store evidence source, date, channel, format, sample size, baseline, metric, and confidence.
- Keep Shorts and Long results separate; segment by topic/traffic source when sample size permits.
- Do not infer CTR from likes or views.
- Do not infer retention from duration or comments.
- Do not promote a hypothesis to HARD_BLOCK solely because it recurs; owner-approved safety/legal rules are a separate class.
- VERIFIED_FIXED requires an explicit before/after metric or repeatable technical reproduction, not merely three clean episode critiques.

## 6. KH pilot sequence

1. Add a non-destructive policy map and conflict register.
2. Define the KH channel identity and voice decision record without changing the existing production voice.
3. Add the editorial scorecard and example review using a real KH script supplied or already present in the repository.
4. Add tests for deterministic lint boundaries and known false positives.
5. Add evidence fields and lifecycle semantics to the learning design; migrate existing lessons only with backward-compatible defaults.
6. Validate generated-instruction output against canonical sources and prove that retired legacy rules do not reappear.
7. Review the diff and pilot results before applying the pattern to the other nine channels.

## 7. Rollout to the other nine channels

After KH acceptance, apply the shared framework while preserving each channel's identity and constraints. Do not clone KH's editorial voice or visual grammar into other channels. Each channel receives its own representative script review and channel-specific acceptance checks.

## 8. Explicit non-goals / safety boundaries

- Do not modify `main`.
- Do not run `sync_all.py`, `sync_ai_files.py`, renderers, packaging, publishing, or app-mirroring scripts during the audit/design phase.
- Do not delete or overwrite production content, historical learning records, voice references, or existing channel profiles.
- Do not switch all channels to two voices or ten voices by assumption; compare actual Vietnamese voice samples and obtain an owner decision.
- Do not claim a change improves virality without measured results.
- Do not open or merge a pull request without owner review.

## 9. Acceptance criteria

- Every active AI instruction has a traceable canonical source.
- No contradictory global visual or voice policy remains unresolved in the pilot.
- Generated files contain no retired rule fragments.
- Technical lint and editorial review are separate and report distinct outcomes.
- Learning rules carry evidence and confidence; hypotheses cannot silently become hard blocks.
- KH passes the pilot checks before rollout to the other nine channels.
- All changes remain isolated to this branch until owner review.
