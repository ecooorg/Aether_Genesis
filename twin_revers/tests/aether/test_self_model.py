import ast
import json
import tempfile
import unittest
from pathlib import Path

from aether.core import self_model

ROOT = Path(__file__).resolve().parents[2]


def make_root(directory, attempts=None, settings=None, drives=None):
    root = Path(directory)
    (root / "aether/state").mkdir(parents=True)
    (root / "aether/config").mkdir(parents=True)
    if attempts is not None:
        (root / self_model.INPUTS["attempts"]).write_text(json.dumps(attempts), encoding="utf-8")
    if settings is not None:
        (root / self_model.INPUTS["settings"]).write_text(settings, encoding="utf-8")
    if drives is not None:
        (root / self_model.INPUTS["drives"]).write_text(json.dumps(drives), encoding="utf-8")
    return root


def attempt(number, status, target="src/a.ts", fitness=0.5):
    return {"attempt_count": number, "workflow_run_id": str(number), "status": status,
            "features": {"target": target, "metric_id": "M-01", "ops": "e4_produced", "ops_effect": 0.4,
                         "e4": "rejected", "e4_effect": 0.01, "fitness": fitness}}


RECORD = {"attempt_count": 3, "max_attempts": 300, "recorded_at": "2026-12-12T00:00:00+00:00", "status": "test_validated",
          "target": "src/a.ts", "global_evolution_enabled": False, "workflow_run_id": "3",
          "attempt_history": [attempt(1, "rolled_back"), attempt(2, "test_validated", "src/b.ts")], "result": {}}
SETTINGS = "evolution:\n  evolution_enabled: false\n  test_evolution_enabled: true\n  max_changed_files: 1\n  allowed_evolution_paths:\n    - a\n    - b\n"


class SelfModelTests(unittest.TestCase):
    def build(self, **kwargs):
        with tempfile.TemporaryDirectory() as directory:
            return self_model.build(make_root(directory, **kwargs))

    def test_snapshot_reflects_recorded_evidence(self):
        snapshot = self.build(attempts=RECORD, settings=SETTINGS, drives={"curiosity": 0.5, "updated_at": "x"})
        self.assertEqual(snapshot["schema"], "aether-self-model@1")
        self.assertEqual((snapshot["mode"], snapshot["evolution_authority"]), ("shadow", False))
        attempts = snapshot["attempts"]
        self.assertEqual((attempts["count"], attempts["ceiling"], attempts["remaining"]), (3, 300, 297))
        self.assertEqual(attempts["by_status"], {"rolled_back": 1, "test_validated": 2})
        self.assertEqual(attempts["by_target"]["src/b.ts"], {"attempts": 1, "test_validated": 1})
        self.assertEqual(snapshot["autonomy"]["evolution_enabled"], False)
        self.assertEqual(snapshot["autonomy"]["allowed_evolution_paths"], 2)
        self.assertEqual(snapshot["drives"], {"curiosity": 0.5})
        self.assertEqual(snapshot["as_of"], RECORD["recorded_at"])
        self.assertEqual(snapshot["budgets"]["verification_runs_per_week"], 100)

    def test_missing_or_corrupt_inputs_are_null_not_guessed(self):
        snapshot = self.build()
        self.assertIsNone(snapshot["attempts"]["count"])
        self.assertIsNone(snapshot["autonomy"]["evolution_enabled"])
        self.assertIsNone(snapshot["drives"])
        self.assertTrue(all(value is None for value in snapshot["sources"].values()))
        broken = self.build(attempts={"attempt_count": "x", "attempt_history": "no"}, settings="::: not yaml [")
        self.assertIsNone(broken["attempts"]["count"])
        self.assertIsNone(broken["autonomy"]["max_changed_files"])

    def test_snapshot_is_deterministic_and_has_no_clock(self):
        first = self_model.render(self.build(attempts=RECORD, settings=SETTINGS))
        second = self_model.render(self.build(attempts=RECORD, settings=SETTINGS))
        self.assertEqual(first, second)
        self.assertEqual(json.loads(first)["as_of"], RECORD["recorded_at"])

    def test_source_digests_change_with_the_input(self):
        one = self.build(attempts=RECORD)
        other = self.build(attempts={**RECORD, "attempt_count": 4})
        key = self_model.INPUTS["attempts"]
        self.assertNotEqual(one["sources"][key], other["sources"][key])

    def test_output_is_refused_inside_state_and_memory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = make_root(directory, attempts=RECORD)
            snapshot = self_model.build(root)
            for relative in ("aether/state/self.json", "aether/memory/x/self.json", "aether/state"):
                with self.assertRaises(ValueError):
                    self_model.write(snapshot, root / relative, root)
            written = self_model.write(snapshot, root / "out" / "self.json", root)
            self.assertEqual(json.loads(written.read_text())["schema"], "aether-self-model@1")
            self.assertFalse((root / "aether/state/self.json").exists())

    def test_repository_snapshot_is_consistent_with_the_guard_flags(self):
        snapshot = self_model.build(ROOT)
        self.assertIs(snapshot["autonomy"]["evolution_enabled"], False)
        self.assertIs(snapshot["evolution_authority"], False)
        json.dumps(snapshot)  # serializable, no secrets by construction
        self.assertNotIn("key", json.dumps(snapshot).lower().replace("keys", ""))

    def test_module_imports_no_network_process_or_model_library(self):
        tree = ast.parse((ROOT / "aether/core/self_model.py").read_text(encoding="utf-8"))
        names = {alias.name.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
        names |= {(node.module or "").split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
        self.assertFalse(names & {"socket", "urllib", "requests", "subprocess", "http", "google", "openai", "time", "datetime"}, names)


if __name__ == "__main__":
    unittest.main()
