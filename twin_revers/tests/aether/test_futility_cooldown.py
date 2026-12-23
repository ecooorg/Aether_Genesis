from aether.core.experiment import drop_futile_targets


def _hist(target, outcomes):
    return [{"features": {"target": target, "lineage": outcome}} for outcome in outcomes]


def test_a_target_with_eight_attempts_without_lineage_acceptance_is_dropped_when_alternatives_exist():
    history = _hist("src/analysis-source.ts", [False] * 8)
    pairs = {"M-05": ["src/analysis-source.ts", "src/analysis-binary.ts"]}
    kept, futile = drop_futile_targets(pairs, history)
    assert kept == {"M-05": ["src/analysis-binary.ts"]} and futile == ["src/analysis-source.ts"]


def test_the_original_pairs_are_kept_when_nothing_else_is_left():
    history = _hist("src/analysis-source.ts", [False] * 9)
    pairs = {"M-05": ["src/analysis-source.ts"]}
    kept, futile = drop_futile_targets(pairs, history)
    assert kept == pairs and futile == []


def test_one_lineage_acceptance_in_the_last_eight_keeps_the_target():
    history = _hist("src/analysis-source.ts", [False] * 7 + [True])
    pairs = {"M-05": ["src/analysis-source.ts", "src/analysis-binary.ts"]}
    assert drop_futile_targets(pairs, history)[1] == []


def test_old_records_without_the_lineage_flag_count_as_not_accepted():
    history = [{"features": {"target": "src/analysis-source.ts", "e4": "rejected"}}] * 8
    pairs = {"M-05": ["src/analysis-source.ts", "src/analysis-binary.ts"]}
    assert drop_futile_targets(pairs, history)[1] == ["src/analysis-source.ts"]
