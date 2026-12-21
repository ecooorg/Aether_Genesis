"""Small deterministic task families for offline loop integration tests."""
from __future__ import annotations

from .benchmark import TaskCase, TaskSuite


def identity_suite(*, version: str = "1", protected: bool = False) -> TaskSuite:
    return TaskSuite(
        suite_id="genesis.identity",
        version=version,
        protected=protected,
        cases=(
            TaskCase("identity-int", 7, 7),
            TaskCase("identity-string", "aether", "aether"),
            TaskCase("identity-list", [1, 2], [1, 2]),
        ),
    )


def increment_suite(*, version: str = "1", protected: bool = False) -> TaskSuite:
    return TaskSuite(
        suite_id="genesis.increment",
        version=version,
        protected=protected,
        cases=(
            TaskCase("increment-zero", 0, 1),
            TaskCase("increment-positive", 4, 5),
            TaskCase("increment-negative", -3, -2),
        ),
    )
