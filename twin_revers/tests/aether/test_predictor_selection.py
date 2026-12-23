import unittest
from pathlib import Path

from aether.core import experiment, outcome_predictor as predictor

PAIRS = {"M-04": ["src/analysis-binary.ts"], "M-05": ["src/analysis-source.ts"], "M-06": ["src/analysis-dependencies.ts"]}


def attempt(number, status, target, metric, fitness):
    return {"attempt_count": number, "workflow_run_id": str(number), "status": status,
            "features": {"target": target, "metric_id": metric, "ops": "e4_produced" if fitness > 0.5 else "none",
                         "ops_effect": 0.4, "e4": "rejected", "e4_effect": 0.01, "fitness": fitness}}


def history(count=40, targets=3, good="src/analysis-source.ts"):
    names = [good, "src/analysis-binary.ts", "src/analysis-dependencies.ts"][:targets]
    rows = []
    for index in range(count):
        target = names[0] if index % 4 else names[index % len(names)]
        rows.append(attempt(index + 1, "test_validated" if target == good else "rolled_back", target,
                            {"src/analysis-source.ts": "M-05", "src/analysis-binary.ts": "M-04"}.get(target, "M-06"),
                            0.8 if target == good else 0.1))
    return rows


class SelectPairsTests(unittest.TestCase):
    def test_gate_met_keeps_only_the_best_ranked_pairs_as_a_subset(self):
        pairs, info = predictor.select_pairs(history(), PAIRS)
        self.assertTrue(info["applied"])
        self.assertEqual(len(info["kept"]), predictor.SELECTION_TOP_K)
        self.assertEqual(info["kept"][0]["target"], "src/analysis-source.ts")
        for metric, targets in pairs.items():
            self.assertTrue(set(targets) <= set(PAIRS[metric]))  # never adds a pair
        self.assertIs(info["evolution_authority"], False)

    def test_too_few_scored_attempts_leave_the_pairs_unchanged(self):
        pairs, info = predictor.select_pairs(history(count=10), PAIRS)
        self.assertEqual(pairs, PAIRS)
        self.assertFalse(info["applied"])
        self.assertEqual(info["reason"], "calibration_gate_not_met")

    def test_fewer_than_three_targets_leave_the_pairs_unchanged(self):
        pairs, info = predictor.select_pairs(history(targets=2), PAIRS)
        self.assertEqual(pairs, PAIRS)
        self.assertFalse(info["applied"])

    def test_a_predictor_that_is_not_better_than_the_base_is_not_used(self):
        noisy = history()
        for index, row in enumerate(noisy):  # outcomes unrelated to the features: the model cannot beat the base rate
            row["status"] = "test_validated" if index % 2 else "rolled_back"
            row["features"]["fitness"] = 0.5
        pairs, info = predictor.select_pairs(noisy, PAIRS)
        if not info["calibration"]["better_than_base"]:
            self.assertEqual(pairs, PAIRS)
            self.assertFalse(info["applied"])

    def test_empty_history_and_empty_pairs_are_safe(self):
        self.assertEqual(predictor.select_pairs([], PAIRS)[0], PAIRS)
        self.assertEqual(predictor.select_pairs(history(), {})[0], {})

    def test_selection_is_deterministic(self):
        self.assertEqual(predictor.select_pairs(history(), PAIRS), predictor.select_pairs(history(), PAIRS))


class ExperimentWiringTests(unittest.TestCase):
    def test_flag_defaults_off_and_only_test_lane_turns_it_on(self):
        self.assertEqual(experiment.predictor_selection_mode({}), "off")
        self.assertEqual(experiment.predictor_selection_mode({"grounding": {"predictor_selection": "active"}}), "off")
        self.assertEqual(experiment.predictor_selection_mode({"grounding": {"predictor_selection": "test_lane"}}), "test_lane")

    def test_without_a_test_lane_prefilter_nothing_is_applied(self):
        self.assertIsNone(experiment._apply_predictor_selection(None, {"grounding": {"predictor_selection": "test_lane"}}))
        prefilter = {"pairs": dict(PAIRS)}
        self.assertIsNone(experiment._apply_predictor_selection(prefilter, {"grounding": {}}))
        self.assertEqual(prefilter["pairs"], PAIRS)

    def test_enabled_selection_narrows_the_offered_pairs_and_records_why(self):
        from unittest import mock

        prefilter = {"pairs": {key: list(value) for key, value in PAIRS.items()}}
        with mock.patch.object(predictor, "load_history", lambda path=None: history()):
            info = experiment._apply_predictor_selection(prefilter, {"grounding": {"predictor_selection": "test_lane"}})
        self.assertTrue(info["applied"])
        self.assertEqual(sum(len(v) for v in prefilter["pairs"].values()), predictor.SELECTION_TOP_K)
        self.assertIs(prefilter["predictor_selection"], info)

    def test_a_failing_predictor_never_blocks_an_attempt(self):
        from unittest import mock

        prefilter = {"pairs": {key: list(value) for key, value in PAIRS.items()}}

        def broken(path=None):
            raise OSError("archive unreadable")

        with mock.patch.object(predictor, "load_history", broken):
            info = experiment._apply_predictor_selection(prefilter, {"grounding": {"predictor_selection": "test_lane"}})
        self.assertFalse(info["applied"])
        self.assertEqual(prefilter["pairs"], PAIRS)

    def test_repository_settings_enable_it_for_the_test_lane_only(self):
        import yaml

        settings = yaml.safe_load((Path(__file__).resolve().parents[2] / "aether/config/settings.yaml").read_text())
        self.assertEqual(settings["grounding"]["predictor_selection"], "test_lane")
        self.assertIs(settings["security"]["evolution_enabled"], False)
        self.assertEqual(settings["security"]["max_changed_files"], 1)


if __name__ == "__main__":
    unittest.main()
