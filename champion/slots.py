"""The decisions of this half that are written as slot formulas (step 05.1).

The formulas below give the same numbers as the built-in ones did. A memory may hold
``slots.json`` with other formulas under the same names; a text that is not a formula for its
slot stops the session.
"""

from __future__ import annotations

import json
from pathlib import Path

from world.session.slots import formula, value


def whole(n: int) -> str:
    """A whole number written with the constants the language has (0, 1, 2)."""
    if n <= 2:
        return str(n)
    return f"(mul 2 {whole(n // 2)})" if n % 2 == 0 else f"(add 1 {whole(n - 1)})"


DEFAULTS = {
    "table": ("share", whole(200)),  # thousandths of the step limit for the table of short programs
    "rules": (
        "share",
        whole(50),
    ),  # thousandths of what is left, for each of the two kinds of rules
    "meet": (
        "share",
        whole(600),
    ),  # thousandths of what is left, at most, for meeting around known programs
    "keep_piece": (
        "keep_piece",
        "saved",
    ),  # the higher, the sooner a piece takes part in the search
    # which doubted answer is asked about first; doubt (chance of being wrong) is in millionths
    "ask": ("ask_value", f"(mul doubt (sub {whole(1_000_000)} doubt))"),
    # what a part costs in the meet search; a move starts with the weight 2 to the minus price
    "price": ("step_price", "(add size 1)"),
}


class Slots:
    def __init__(self, memory: Path | None) -> None:
        kept = memory / "slots.json" if memory is not None else None
        self.texts = json.loads(kept.read_text(encoding="utf-8")) if kept and kept.is_file() else {}
        self._trees = {
            name: formula(slot, self.texts.get(name, text))
            for name, (slot, text) in DEFAULTS.items()
        }
        self._built_in = {name: formula(slot, text) for name, (slot, text) in DEFAULTS.items()}

    def number(self, name: str, inputs: dict[str, int]) -> int:
        """What the formula gives; the built-in one where it divides by zero or grows too large."""
        made = value(self._trees[name], inputs)
        return value(self._built_in[name], inputs) if made is None else made

    def save(self, folder: Path) -> None:
        if self.texts:
            (folder / "slots.json").write_text(
                json.dumps(self.texts, sort_keys=True) + "\n", encoding="utf-8"
            )
