from __future__ import annotations

from pathlib import Path
from runpy import run_path


def test_stage_a_script_writes_replayable_evidence_bundle(tmp_path: Path) -> None:
    script = Path(__file__).parents[1] / "scripts" / "run_development_evolution.py"
    namespace = run_path(str(script))
    summary = namespace["run"](tmp_path / "development-run")

    assert summary["candidate_count"] == 2
    assert summary["accepted_count"] == 1
    assert summary["archive_candidate_count"] == 2
    output = tmp_path / "development-run"
    assert (output / "run-manifest.json").is_file()
    assert (output / "results.json").is_file()
    assert (output / "pre-batch-checkpoint.json").is_file()
    assert (output / "final-checkpoint.json").is_file()


def test_stage_a_profiles_cover_distinct_input_domains(tmp_path: Path) -> None:
    script = Path(__file__).parents[1] / "scripts" / "run_development_evolution.py"
    namespace = run_path(str(script))
    profiles = {
        "negative-zero": ((-5, -1, 0, 1, 5), 3),
        "wide-range": ((-1000, -17, 17, 1000), 1),
        "sparse-extremes": ((-9999, -100, 100, 9999), 3),
    }
    summaries = [
        namespace["run"](tmp_path / name, name, values, target_offset)
        for name, (values, target_offset) in profiles.items()
    ]

    assert len({item["suite_sha256"] for item in summaries}) == len(profiles)
    assert all(item["candidate_count"] == 2 for item in summaries)
    assert all(item["accepted_count"] == 1 for item in summaries)
    assert all(item["ledger_verified"] for item in summaries)
    accepted_ids = [
        next(result["experiment_id"] for result in item["results"] if result["accepted"])
        for item in summaries
    ]
    assert accepted_ids == [
        "integer-literal-0-plus-one",
        "integer-literal-0-minus-one",
        "integer-literal-0-plus-one",
    ]



def test_seeded_fixture_generation_is_reproducible_and_domain_bounded() -> None:
    script = Path(__file__).parents[1] / "scripts" / "run_development_evolution.py"
    namespace = run_path(str(script))
    generate = namespace["_seeded_values"]
    base = (-5, 0, 5)
    first = generate(base, seed=13, minimum=-100, maximum=100)
    second = generate(base, seed=13, minimum=-100, maximum=100)
    third = generate(base, seed=14, minimum=-100, maximum=100)

    assert first == second
    assert first != third
    assert set(base).issubset(first)
    assert len(first) == len(base) + 8
    assert all(-100 <= value <= 100 for value in first)


def test_seeded_fixture_generation_rejects_invalid_ranges() -> None:
    script = Path(__file__).parents[1] / "scripts" / "run_development_evolution.py"
    namespace = run_path(str(script))
    generate = namespace["_seeded_values"]

    import pytest

    with pytest.raises(ValueError, match="range and count"):
        generate((0,), seed=1, minimum=2, maximum=1)
    with pytest.raises(ValueError, match="inside the configured range"):
        generate((9,), seed=1, minimum=0, maximum=5)
