# KH PILOT — EVIDENCE-BASED LEARNING MIGRATION NOTES

## Scope

The new `tools/evidence_learning.py` module is additive. It does not modify
`self_learning_engine.py`, existing `learning_db.json` files, `BAI_HOC_KENH.md`,
or generated AI instructions. This is intentional: existing records must not be
rewritten until a compatibility migration has been reviewed.

## What the legacy engine currently does

- A repeated HIGH-severity lesson can become `HARD_BLOCK` after two occurrences.
- Other lessons can become `HARD_BLOCK` after three occurrences.
- Three clean episodes can move a lesson to `VERIFIED_FIXED`.
- Crawl-derived heuristics can create lessons from public metadata and fixed thresholds.
- Active lessons are rendered into `ACTIVE_LESSONS.md`, then injected into generated
  channel instructions by `sync_ai_files.py`.

These are useful memory mechanisms, but recurrence is not proof of causation and
three clean episodes do not necessarily prove a fix.

## New evidence lifecycle

`OBSERVED → HYPOTHESIS → EXPERIMENT → MEASURED → CONFIRMED`

A record should include:
- channel and format (Shorts / Long);
- evidence source and capture date;
- metric name and definition;
- sample size;
- baseline and observed value;
- experiment identifier and reviewer decision.

A record can be rejected or returned to hypothesis when evidence does not support it.

## Hard-block policy

The new helper only allows hard-block eligibility for a confirmed, owner-approved
safety, legal, copyright, or critical technical invariant. Creative preferences,
pacing theories, topic patterns, and performance correlations are not hard blocks.

This does not remove existing legacy hard blocks. They must be reviewed and migrated
with an explicit owner-approved mapping; no bulk downgrade or deletion is performed.

## Metric guardrails

- Never infer CTR from views, likes, or comments.
- Never infer audience retention from duration or comment sentiment.
- Compare Shorts with Shorts and Long with Long.
- Prefer matched topic/traffic-source cohorts and note major confounders.
- Treat public crawler statistics as descriptive, not as private Studio analytics.
- A numeric threshold in the helper is an eligibility floor, not proof that an
  experiment is statistically conclusive. Reviewers must consider variance,
  exposure, traffic source, and repeatability before confirmation.

## Safe adoption sequence

1. Review and run unit tests for `evidence_learning.py`.
2. Add an export-only adapter that reads legacy records and emits a separate
   migration preview; do not write back to the legacy database.
3. Review mapping for each legacy status and evidence field.
4. Pilot one KH learning record with a documented experiment.
5. Only after owner review, add optional evidence fields to new records while
   retaining old fields and defaults.
6. Update `ACTIVE_LESSONS.md` rendering to show only owner-approved confirmed
   rules as mandatory; display hypotheses as advisory.
7. Redesign `sync_ai_files.py` regeneration safety before connecting any new
   learning output to generated instructions.

## Known limitation

The helper's minimum sample and effect-size checks are conservative safeguards,
not statistical significance tests. It intentionally does not calculate p-values
or claim causal impact. Experiment design and interpretation remain review tasks.
