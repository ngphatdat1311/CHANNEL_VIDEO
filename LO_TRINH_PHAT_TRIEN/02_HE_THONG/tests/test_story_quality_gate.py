"""Unit tests for story_quality_gate.py; run with python3 -m unittest discover -s LO_TRINH_PHAT_TRIEN/02_HE_THONG/tests -p 'test_story_quality_gate.py'."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "tools" / "story_quality_gate.py"
spec = importlib.util.spec_from_file_location("story_quality_gate", MODULE)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def valid_review():
    return {
        "channel": "KH",
        "episode": "KH_TEST_001",
        "format": "short",
        "reviewer": "test",
        "review_date": "2026-12-30",
        "scores": {
            key: {"score": 4, "evidence": "Script line 3", "reason": "Clear and specific."}
            for key in gate.DIMENSIONS
        },
        "diagnosis": {
            "strongest_beat": "Opening contrast",
            "weakest_beat": "Middle explanation",
            "rewrite_proposal": "Replace abstract sentence with a kitchen example.",
            "evidence_risks": "Verify the pressure figure against a primary source.",
            "visual_direction": "Show the physical mechanism in a cutaway.",
        },
        "decision": "REVISE",
        "technical_gates": {
            "fact_check": "NOT_RUN",
            "safety": "PASS",
            "copyright": "NOT_RUN",
            "technical_qa": "NOT_RUN",
        },
    }


class StoryQualityGateTests(unittest.TestCase):
    def test_complete_review_passes(self):
        result = gate.validate_review(valid_review())
        self.assertTrue(result["passed"])
        self.assertEqual(result["total_score"], 28)

    def test_missing_evidence_fails(self):
        review = valid_review()
        review["scores"]["hook_clarity"]["evidence"] = ""
        result = gate.validate_review(review)
        self.assertFalse(result["passed"])
        self.assertTrue(any("MISSING_EVIDENCE" in item for item in result["errors"]))

    def test_non_kh_channel_fails_pilot_scope(self):
        review = valid_review()
        review["channel"] = "LS"
        result = gate.validate_review(review)
        self.assertFalse(result["passed"])
        self.assertTrue(any("PILOT_CHANNEL" in item for item in result["errors"]))

    def test_editorial_ready_does_not_bypass_gates(self):
        review = valid_review()
        review["decision"] = "READY_FOR_TECHNICAL_QA"
        result = gate.validate_review(review)
        self.assertTrue(result["passed"])
        self.assertTrue(any("READY_BUT_GATES_OPEN" in item for item in result["warnings"]))

    def test_unhashable_technical_gate_does_not_crash(self):
        review = valid_review()
        review["technical_gates"]["safety"] = ["PASS"]
        result = gate.validate_review(review)
        self.assertFalse(result["passed"])
        self.assertTrue(any("INVALID_GATE" in item for item in result["errors"]))

    def test_invalid_format_fails(self):
        review = valid_review()
        review["format"] = "vertical-ish"
        result = gate.validate_review(review)
        self.assertFalse(result["passed"])
        self.assertTrue(any("INVALID_FORMAT" in item for item in result["errors"]))

    def test_score_out_of_range_fails(self):
        review = valid_review()
        review["scores"]["payoff_ending"]["score"] = 6
        result = gate.validate_review(review)
        self.assertFalse(result["passed"])
        self.assertTrue(any("INVALID_SCORE" in item for item in result["errors"]))


if __name__ == "__main__":
    unittest.main()
