"""Unit tests for SingularWind decision-envelope freshness guard."""

import copy
import json
import math
import unittest

from singularwind_guard import evaluate


class TestSingularWindGuard(unittest.TestCase):
    """Test suite for evaluate function covering AC1-AC5."""

    def _valid_envelope(self):
        return {
            "candidate_digest": "abc123sha",
            "expires_at": 1000.0,
            "approved": True,
            "evidence_complete": True,
            "effect_status": "confirmed",
        }

    def test_ac1_success_case(self):
        """AC1: Complete, approved, current, unexpired envelope returns allowed True and empty reasons."""
        envelope = self._valid_envelope()
        candidate = "abc123sha"
        now = 500.0

        res = evaluate(envelope, candidate, now)
        self.assertTrue(res["allowed"])
        self.assertEqual(res["reasons"], [])

    def test_ac2_mismatched_candidate(self):
        """AC2: Candidate mismatch returns allowed False and explanatory reasons."""
        envelope = self._valid_envelope()
        res = evaluate(envelope, "different_digest", 500.0)
        self.assertFalse(res["allowed"])
        self.assertTrue(any("mismatch" in r.lower() for r in res["reasons"]))

    def test_ac2_missing_candidate(self):
        """AC2: Missing candidate digest returns allowed False and explanatory reasons."""
        envelope = self._valid_envelope()
        del envelope["candidate_digest"]
        res = evaluate(envelope, "abc123sha", 500.0)
        self.assertFalse(res["allowed"])
        self.assertTrue(any("candidate_digest" in r.lower() for r in res["reasons"]))

    def test_ac2_empty_candidate(self):
        """AC2: Empty string candidate digest returns allowed False."""
        envelope = self._valid_envelope()
        envelope["candidate_digest"] = ""
        res = evaluate(envelope, "", 500.0)
        self.assertFalse(res["allowed"])

    def test_ac2_absent_approval(self):
        """AC2: Absent or non-True approved flag returns allowed False."""
        envelope = self._valid_envelope()
        envelope["approved"] = False
        res = evaluate(envelope, "abc123sha", 500.0)
        self.assertFalse(res["allowed"])
        self.assertTrue(any("approved" in r.lower() for r in res["reasons"]))

    def test_ac2_incomplete_evidence(self):
        """AC2: Incomplete evidence returns allowed False."""
        envelope = self._valid_envelope()
        envelope["evidence_complete"] = False
        res = evaluate(envelope, "abc123sha", 500.0)
        self.assertFalse(res["allowed"])
        self.assertTrue(any("evidence_complete" in r.lower() for r in res["reasons"]))

    def test_ac2_expired_time(self):
        """AC2: Expired envelope (expires_at <= now) returns allowed False."""
        envelope = self._valid_envelope()
        envelope["expires_at"] = 500.0
        res = evaluate(envelope, "abc123sha", 500.0)
        self.assertFalse(res["allowed"])
        self.assertTrue(any("expired" in r.lower() for r in res["reasons"]))

        res_past = evaluate(envelope, "abc123sha", 600.0)
        self.assertFalse(res_past["allowed"])
        self.assertTrue(any("expired" in r.lower() for r in res_past["reasons"]))

    def test_ac2_uncertain_effect(self):
        """AC2: Uncertain effect status returns allowed False."""
        envelope = self._valid_envelope()
        envelope["effect_status"] = "uncertain"
        res = evaluate(envelope, "abc123sha", 500.0)
        self.assertFalse(res["allowed"])
        self.assertTrue(any("effect_status" in r.lower() for r in res["reasons"]))

    def test_ac3_missing_fields(self):
        """AC3: Missing envelope fields fail closed without exceptions."""
        envelope = {}
        res = evaluate(envelope, "abc123sha", 500.0)
        self.assertFalse(res["allowed"])
        self.assertGreaterEqual(len(res["reasons"]), 4)

    def test_ac3_non_dict_envelopes(self):
        """AC3: Non-dict envelopes fail closed without exceptions."""
        for invalid_env in [None, "string", 123, ["list"], True]:
            res = evaluate(invalid_env, "abc123sha", 500.0)
            self.assertFalse(res["allowed"])
            self.assertTrue(any("dictionary" in r.lower() for r in res["reasons"]))

    def test_ac3_booleans_used_as_numbers(self):
        """AC3: Booleans used as numeric times fail closed without exceptions."""
        envelope = self._valid_envelope()
        envelope["expires_at"] = True
        res = evaluate(envelope, "abc123sha", 500.0)
        self.assertFalse(res["allowed"])
        self.assertTrue(any("expires_at" in r.lower() for r in res["reasons"]))

        envelope = self._valid_envelope()
        res_now = evaluate(envelope, "abc123sha", True)
        self.assertFalse(res_now["allowed"])
        self.assertTrue(any("now" in r.lower() for r in res_now["reasons"]))

    def test_ac3_non_finite_numeric_times(self):
        """AC3: Non-finite numeric times (inf, -inf, nan) fail closed without exceptions."""
        for non_finite in [float("inf"), float("-inf"), float("nan"), math.inf, math.nan]:
            envelope = self._valid_envelope()
            envelope["expires_at"] = non_finite
            res = evaluate(envelope, "abc123sha", 500.0)
            self.assertFalse(res["allowed"])

            envelope = self._valid_envelope()
            res_now = evaluate(envelope, "abc123sha", non_finite)
            self.assertFalse(res_now["allowed"])

    def test_ac4_deterministic_and_json_serializable(self):
        """AC4: Results are deterministic and JSON serializable."""
        envelope = self._valid_envelope()
        res1 = evaluate(envelope, "abc123sha", 500.0)
        res2 = evaluate(envelope, "abc123sha", 500.0)
        self.assertEqual(res1, res2)

        serialized = json.dumps(res1)
        deserialized = json.loads(serialized)
        self.assertEqual(res1, deserialized)

        # Failure case determinism and serialization
        fail_env = {"approved": False}
        fail_res1 = evaluate(fail_env, None, "bad_time")
        fail_res2 = evaluate(fail_env, None, "bad_time")
        self.assertEqual(fail_res1, fail_res2)
        json.loads(json.dumps(fail_res1))

    def test_ac4_input_preservation(self):
        """AC4: The input objects remain unchanged."""
        envelope = self._valid_envelope()
        envelope_copy = copy.deepcopy(envelope)
        candidate = "abc123sha"
        now = 500.0

        evaluate(envelope, candidate, now)
        self.assertEqual(envelope, envelope_copy)

        # Check input preservation on failure case with nested structures
        dirty_envelope = {
            "candidate_digest": "abc",
            "nested": {"key": [1, 2, 3]},
        }
        dirty_copy = copy.deepcopy(dirty_envelope)
        evaluate(dirty_envelope, "abc", 100.0)
        self.assertEqual(dirty_envelope, dirty_copy)


if __name__ == "__main__":
    unittest.main()
