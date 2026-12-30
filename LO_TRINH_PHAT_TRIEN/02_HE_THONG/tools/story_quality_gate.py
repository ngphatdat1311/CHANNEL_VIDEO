#!/usr/bin/env python3
"""KH Story Quality Gate — evidence-backed editorial review schema.

This tool validates a human/AI-authored review record. It does not claim to
measure virality, infer retention, or replace factual, copyright, safety, or
technical QA. Each score must be supported by a concrete script/storyboard
reference and a reason.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DIMENSIONS = (
    "hook_clarity",
    "viewer_relevance",
    "narrative_progression",
    "explanation_clarity",
    "visual_story_alignment",
    "payoff_ending",
    "originality_channel_fit",
)
DECISIONS = {"REBUILD", "REVISE", "READY_FOR_TECHNICAL_QA"}
FORMATS = {"short", "long"}
GATE_STATES = {"PASS", "FAIL", "NOT_RUN"}


def validate_review(data: dict) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(data, dict):
        return {"passed": False, "errors": ["Review root must be a JSON object."], "warnings": []}

    for field in ("channel", "episode", "format", "reviewer", "review_date"):
        if not str(data.get(field, "")).strip():
            errors.append(f"MISSING_METADATA: {field} is required.")

    if str(data.get("format", "")).lower() not in FORMATS:
        errors.append("INVALID_FORMAT: format must be short or long.")

    if str(data.get("channel", "")).upper() != "KH":
        errors.append("PILOT_CHANNEL: this first version is scoped to KH only.")

    scores = data.get("scores")
    if not isinstance(scores, dict):
        errors.append("MISSING_SCORES: scores must be an object keyed by the seven dimensions.")
        scores = {}

    total = 0
    for key in DIMENSIONS:
        item = scores.get(key)
        if not isinstance(item, dict):
            errors.append(f"MISSING_DIMENSION: {key}.")
            continue
        score = item.get("score")
        if isinstance(score, bool) or not isinstance(score, int) or not 0 <= score <= 5:
            errors.append(f"INVALID_SCORE: {key}.score must be an integer from 0 to 5.")
        else:
            total += score
        if not str(item.get("evidence", "")).strip():
            errors.append(f"MISSING_EVIDENCE: {key} needs a script line, storyboard beat, or timestamp.")
        if not str(item.get("reason", "")).strip():
            errors.append(f"MISSING_REASON: {key} needs a short explanation.")

    diagnosis = data.get("diagnosis", {})
    if not isinstance(diagnosis, dict):
        errors.append("INVALID_DIAGNOSIS: diagnosis must be an object.")
        diagnosis = {}
    for field in ("strongest_beat", "weakest_beat", "rewrite_proposal", "evidence_risks", "visual_direction"):
        if not str(diagnosis.get(field, "")).strip():
            errors.append(f"MISSING_DIAGNOSIS: {field} is required.")

    decision = str(data.get("decision", "")).upper()
    if decision not in DECISIONS:
        errors.append("INVALID_DECISION: choose REBUILD, REVISE, or READY_FOR_TECHNICAL_QA.")

    technical = data.get("technical_gates", {})
    if not isinstance(technical, dict):
        errors.append("INVALID_TECHNICAL_GATES: technical_gates must be an object.")
        technical = {}
    for gate in ("fact_check", "safety", "copyright", "technical_qa"):
        state = technical.get(gate)
        if not isinstance(state, str) or state not in GATE_STATES:
            errors.append(f"INVALID_GATE: technical_gates.{gate} must be PASS, FAIL, or NOT_RUN.")

    if decision == "READY_FOR_TECHNICAL_QA" and any(
        technical.get(g) != "PASS" for g in ("fact_check", "safety", "copyright")
    ):
        warnings.append("READY_BUT_GATES_OPEN: editorial decision does not clear fact, safety, or copyright gates.")

    return {
        "passed": not errors,
        "channel": str(data.get("channel", "")).upper(),
        "episode": data.get("episode", ""),
        "total_score": total if all(isinstance(scores.get(k), dict) and isinstance(scores[k].get("score"), int) and not isinstance(scores[k].get("score"), bool) and 0 <= scores[k]["score"] <= 5 for k in DIMENSIONS) else None,
        "max_score": 35,
        "decision": decision or None,
        "errors": errors,
        "warnings": warnings,
        "note": "Editorial score is not a virality prediction and cannot override mandatory production gates.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a KH Story Quality Gate review JSON.")
    parser.add_argument("--file", required=True, help="Path to review JSON.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    args = parser.parse_args()
    path = Path(args.file)
    if not path.is_file():
        print(f"[ERROR] File not found: {path}", file=sys.stderr)
        return 2
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[ERROR] Cannot read valid JSON: {exc}", file=sys.stderr)
        return 2

    result = validate_review(data)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"KH STORY QUALITY GATE — {result.get('episode', '')}")
        print(f"Score: {result.get('total_score')}/{result.get('max_score')}")
        print(f"Decision: {result.get('decision')}")
        for error in result["errors"]:
            print(f"[FAIL] {error}")
        for warning in result["warnings"]:
            print(f"[WARN] {warning}")
        if result["passed"]:
            print("[PASS] Review record is complete.")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
