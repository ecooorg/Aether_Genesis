"""Genesis arena patch author: answer parsing and static checks.

No model and no execution of patched code.
"""

import importlib.util
import json
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("arena_patch", ROOT / "scripts" / "arena_patch.py")
ap = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ap)

SOURCE = (
    "import math\n\n\nclass NoveltySearch:\n    def __init__(self, neighbors: int = 5) -> None:\n"
    "        self.neighbors = neighbors\n\n\nclass ParentSelector:\n"
    "    def __init__(self, novelty_weight: float = 0.25) -> None:\n"
    "        self.w = novelty_weight\n"
)


def make_twin(root: Path) -> Path:
    target = root / "aether/core/outcome_predictor.py"
    target.parent.mkdir(parents=True)
    target.write_text(SOURCE, encoding="utf-8")
    (root / "MANIFEST.json").write_text(
        json.dumps({"files": [{"path": "aether/core/outcome_predictor.py", "sha256": "x"}]}),
        encoding="utf-8",
    )
    return root


def test_parse_answer_accepts_a_valid_edit_list_and_rejects_the_rest():
    good = json.dumps({"idea": "i", "edits": [{"find": "a", "replace": "b"}]})
    assert ap.parse_answer("text " + good + " tail")[1] == [
        {"path": "aether/core/outcome_predictor.py", "find": "a", "replace": "b"}
    ]
    assert ap.parse_answer("no json") is None
    assert ap.parse_answer(json.dumps({"edits": []})) is None
    assert ap.parse_answer(json.dumps({"edits": [{"find": "a", "replace": "a"}]})) is None
    too_many = {"edits": [{"find": str(i), "replace": "x"} for i in range(ap.MAX_EDITS + 1)]}
    assert ap.parse_answer(json.dumps(too_many)) is None


def test_apply_static_requires_a_unique_find_and_valid_python():
    assert ap.apply_static(SOURCE, [{"find": "= 0.25", "replace": "= 0.3"}])[1] == "ok"
    assert ap.apply_static(SOURCE, [{"find": "self", "replace": "me"}])[1] == "find_not_unique"
    assert ap.apply_static(
        SOURCE, [{"find": "def __init__(self, neighbors: int = 5) -> None:", "replace": "def ("}]
    )[1].startswith("syntax_error")


def test_propose_writes_only_statically_valid_patches(tmp_path):
    twin = make_twin(tmp_path / "twin")
    answers = iter(
        [
            json.dumps({"idea": "tune", "edits": [{"find": "= 0.25", "replace": "= 0.3"}]}),
            "garbage",
        ]
    )
    written = ap.propose(
        twin,
        tmp_path / "out",
        "sha",
        2,
        lambda prompt: next(answers),
        now=datetime(2026, 12, 20, tzinfo=UTC),
    )
    assert (
        len(written) == 1
        and written[0]["schema"] == "arena-patch@1"
        and written[0]["twin"] == "aether_reverse"
    )
    assert len(list((tmp_path / "out").glob("*.json"))) == 1
