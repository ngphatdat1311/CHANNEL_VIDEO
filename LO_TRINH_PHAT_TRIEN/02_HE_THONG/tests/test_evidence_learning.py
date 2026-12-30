"""Tests for evidence_learning.py."""
import importlib.util
import unittest
from math import nan
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "tools" / "evidence_learning.py"
spec = importlib.util.spec_from_file_location("evidence_learning", MODULE)
learning = importlib.util.module_from_spec(spec)
spec.loader.exec_module(learning)


def measured_record():
    record = learning.new_learning_record(
        channel="KH",
        category="pacing",
        title="Short hook test",
        hypothesis="A shorter opening improves viewed-vs-swiped rate.",
        fmt="short",
        evidence_source="YouTube Studio export: experiment KH-01",
        sample_size=24,
        metric="viewed_vs_swiped",
        baseline=0.50,
        observed=0.57,
    )
    record = learning.transition(record, "HYPOTHESIS", note="Observed pattern; not yet a rule.")
    record = learning.transition(record, "EXPERIMENT", note="A/B test with matched topic and format.")
    return learning.transition(record, "MEASURED", note="Compared matched cohorts.")


class EvidenceLearningTests(unittest.TestCase):
    def test_lifecycle_requires_order(self):
        record = learning.new_learning_record(
            channel="KH", category="script", title="x", hypothesis="y"
        )
        with self.assertRaises(ValueError):
            learning.transition(record, "CONFIRMED")

    def test_measured_sufficient_evidence_can_be_confirmed(self):
        record = measured_record()
        self.assertTrue(learning.confirmation_eligibility(record)[0])
        confirmed = learning.confirm(record, reviewer="owner", note="Replicated in pilot.")
        self.assertEqual(confirmed["status"], "CONFIRMED")
        self.assertEqual(confirmed["confirmed_by"], "owner")

    def test_low_sample_cannot_be_confirmed(self):
        record = measured_record()
        record["sample_size"] = 3
        eligible, reasons = learning.confirmation_eligibility(record)
        self.assertFalse(eligible)
        self.assertTrue(any("sample_size" in reason for reason in reasons))

    def test_empty_metadata_is_rejected(self):
        with self.assertRaises(ValueError):
            learning.new_learning_record(channel="KH", category="", title="x", hypothesis="y")

    def test_invalid_confirmation_threshold_is_rejected(self):
        record = measured_record()
        eligible, reasons = learning.confirmation_eligibility(record, minimum_sample=0)
        self.assertFalse(eligible)
        self.assertTrue(any("minimum_sample" in reason for reason in reasons))

    def test_non_dict_record_returns_validation_error(self):
        eligible, reasons = learning.confirmation_eligibility(None)
        self.assertFalse(eligible)
        self.assertTrue(reasons)

    def test_boolean_sample_size_is_rejected(self):
        with self.assertRaises(ValueError):
            learning.new_learning_record(channel="KH", category="pacing", title="x", hypothesis="y", sample_size=True)

    def test_non_finite_measurement_is_rejected(self):
        with self.assertRaises(ValueError):
            learning.new_learning_record(channel="KH", category="pacing", title="x", hypothesis="y", baseline=nan)

    def test_zero_baseline_cannot_be_confirmed(self):
        record = measured_record()
        record["baseline"] = 0
        eligible, reasons = learning.confirmation_eligibility(record)
        self.assertFalse(eligible)
        self.assertTrue(any("zero baseline" in reason for reason in reasons))

    def test_creative_rule_cannot_hard_block(self):
        record = measured_record()
        record = learning.confirm(record, reviewer="owner", note="Confirmed with evidence.")
        record["category"] = "pacing"
        record["owner_approved"] = True
        self.assertFalse(learning.can_hard_block(record))

    def test_owner_approved_safety_rule_can_hard_block(self):
        record = measured_record()
        record = learning.confirm(record, reviewer="owner", note="Confirmed safety invariant.")
        record["category"] = "safety"
        record["owner_approved"] = True
        self.assertTrue(learning.can_hard_block(record))


if __name__ == "__main__":
    unittest.main()
