"""The slot search on planted scores (step 05.2)."""

import random

from world.session.slots import formula, value

from champion.dreamer.search import search, split, write

FAMILIES = [f"family{k}" for k in range(60)]


def _cases(name):
    rng = random.Random(name)
    return [{key: rng.randrange(50) for key in ("uses", "saved", "age")} for _ in range(12)]


def _pairs(text, name):
    """How many pairs of a family's cases the formula orders as their uses do."""
    tree = formula("keep_piece", text)
    made = [(value(tree, case), case["uses"]) for case in _cases(name)]
    return sum(
        (a is not None and b is not None and x != y and (a - b) * (x - y) > 0)
        for a, x in made
        for b, y in made
    )


def test_finds_a_planted_better_formula():
    def score(text, families):
        return {name: _pairs(text, name) for name in families}

    found = search("keep_piece", "saved", score, FAMILIES, seed=1, tries=400)
    assert found.accepted
    assert found.wins > found.losses
    assert score(found.text, FAMILIES) != score("saved", FAMILIES)


def test_refuses_a_formula_that_fits_only_the_searched_families():
    searched, left_out = split(FAMILIES)
    assert left_out and not set(searched) & set(left_out)

    def score(text, families):  # uses helps where the search looks and harms elsewhere
        return {
            name: _pairs(text, name) if name in searched else -_pairs(text, name)
            for name in families
        }

    found = search("keep_piece", "saved", score, FAMILIES, seed=1, tries=400)
    assert found.searched > 0
    assert not found.accepted


def test_the_written_tree_reads_back():
    tree = formula("keep_piece", "(add uses (mul 2 age))")
    assert formula("keep_piece", write(tree)) == tree
