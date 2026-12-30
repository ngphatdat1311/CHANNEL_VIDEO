"""Evidence-based learning lifecycle primitives for the CHANNEL_VIDEO pilot.

This module is deliberately additive: it does not rewrite existing learning_db.json
records or change the legacy self_learning_engine.py behavior. It provides a
safe, testable schema and promotion policy for a later migration.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import date
from math import isfinite
from typing import Any

STATUSES = {"OBSERVED", "HYPOTHESIS", "EXPERIMENT", "MEASURED", "CONFIRMED", "REJECTED"}
FORMATS = {"short", "long", "unknown"}
METRICS = {
    "views", "views_per_day", "impressions", "ctr", "viewed_vs_swiped",
    "average_view_duration", "average_percentage_viewed", "likes_rate",
    "comments_rate", "technical_defect_rate",
}


def new_learning_record(
    *,
    channel: str,
    category: str,
    title: str,
    hypothesis: str,
    fmt: str = "unknown",
    evidence_source: str = "",
    sample_size: int = 0,
    metric: str = "",
    baseline: float | None = None,
    observed: float | None = None,
) -> dict[str, Any]:
    for field_name, value in (("channel", channel), ("category", category), ("title", title), ("hypothesis", hypothesis)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} must be a non-empty string")
    if fmt not in FORMATS:
        raise ValueError(f"format must be one of {sorted(FORMATS)}")
    if isinstance(sample_size, bool) or not isinstance(sample_size, int) or sample_size < 0:
        raise ValueError("sample_size must be a non-negative integer")
    for field_name, value in (("baseline", baseline), ("observed", observed)):
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value)):
            raise ValueError(f"{field_name} must be a finite number or None")
    if metric and metric not in METRICS:
        raise ValueError(f"unsupported metric: {metric}")
    return {
        "schema_version": 1,
        "channel": channel.upper(),
        "category": category,
        "title": title,
        "hypothesis": hypothesis,
        "status": "OBSERVED",
        "format": fmt,
        "evidence_source": evidence_source,
        "sample_size": sample_size,
        "metric": metric,
        "baseline": baseline,
        "observed": observed,
        "experiment_id": None,
        "created_at": date.today().isoformat(),
        "updated_at": date.today().isoformat(),
        "decision_note": "",
    }


def transition(record: dict[str, Any], target: str, *, note: str = "") -> dict[str, Any]:
    if not isinstance(record, dict):
        raise ValueError("record must be a dictionary")
    if target not in STATUSES:
        raise ValueError(f"invalid status: {target}")
    allowed = {
        "OBSERVED": {"HYPOTHESIS", "REJECTED"},
        "HYPOTHESIS": {"EXPERIMENT", "REJECTED"},
        "EXPERIMENT": {"MEASURED", "REJECTED"},
        "MEASURED": {"CONFIRMED", "HYPOTHESIS", "REJECTED"},
        "CONFIRMED": {"HYPOTHESIS"},
        "REJECTED": {"HYPOTHESIS"},
    }
    current = record.get("status", "OBSERVED")
    if current not in STATUSES:
        raise ValueError(f"record has invalid status: {current}")
    if target not in allowed.get(current, set()):
        raise ValueError(f"transition not allowed: {current} -> {target}")
    out = deepcopy(record)
    out["status"] = target
    out["updated_at"] = date.today().isoformat()
    out["decision_note"] = note
    return out


def confirmation_eligibility(
    record: dict[str, Any],
    *,
    minimum_sample: int = 10,
    minimum_effect: float = 0.05,
) -> tuple[bool, list[str]]:
    """Conservative eligibility check; owner/reviewer still makes final decision.

    Effect is relative change from a non-zero baseline. A metric must be explicit,
    with matching format and a documented evidence source.
    """
    reasons: list[str] = []
    if not isinstance(record, dict):
        return False, ["record must be a dictionary"]
    if isinstance(minimum_sample, bool) or not isinstance(minimum_sample, int) or minimum_sample < 1:
        return False, ["minimum_sample must be a positive integer"]
    if isinstance(minimum_effect, bool) or not isinstance(minimum_effect, (int, float)) or not isfinite(minimum_effect) or minimum_effect < 0:
        return False, ["minimum_effect must be a finite non-negative number"]
    if record.get("status") != "MEASURED":
        reasons.append("record must be in MEASURED status")
    if record.get("format") not in {"short", "long"}:
        reasons.append("format must be segmented as short or long")
    if not str(record.get("evidence_source", "")).strip():
        reasons.append("evidence_source is required")
    if record.get("metric") not in METRICS:
        reasons.append("a supported metric is required")
    sample = record.get("sample_size")
    if isinstance(sample, bool) or not isinstance(sample, int) or sample < minimum_sample:
        reasons.append(f"sample_size must be at least {minimum_sample}")
    baseline, observed = record.get("baseline"), record.get("observed")
    if (isinstance(baseline, bool) or isinstance(observed, bool)
        or not isinstance(baseline, (int, float)) or not isinstance(observed, (int, float))):
        reasons.append("numeric baseline and observed values are required")
    elif not isfinite(baseline) or not isfinite(observed):
        reasons.append("baseline and observed values must be finite")
    elif baseline == 0:
        reasons.append("relative effect cannot be calculated from a zero baseline")
    else:
        effect = (observed - baseline) / abs(baseline)
        if abs(effect) < minimum_effect:
            reasons.append(f"effect magnitude is below {minimum_effect:.1%}")
    return not reasons, reasons


def confirm(record: dict[str, Any], *, reviewer: str, note: str) -> dict[str, Any]:
    if not isinstance(record, dict):
        raise ValueError("record must be a dictionary")
    eligible, reasons = confirmation_eligibility(record)
    if not eligible:
        raise ValueError("cannot confirm: " + "; ".join(reasons))
    if not isinstance(reviewer, str) or not reviewer.strip() or not isinstance(note, str) or not note.strip():
        raise ValueError("reviewer and decision note are required")
    out = transition(record, "CONFIRMED", note=note)
    out["confirmed_by"] = reviewer
    return out


def can_hard_block(record: dict[str, Any]) -> bool:
    """Only owner-approved safety/legal/technical invariants can hard-block.

    Performance and creative hypotheses are never promoted to hard blocks here.
    """
    return (
        record.get("category") in {"safety", "legal", "copyright", "critical_technical"}
        and record.get("owner_approved") is True
        and record.get("status") == "CONFIRMED"
    )
