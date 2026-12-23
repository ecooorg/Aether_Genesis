"""AD-1 / H1: read-only Self-Model snapshot of Aether, built deterministically from files already in the repository.

The snapshot summarizes what Aether can say about itself from recorded evidence: attempt counts and outcomes per
target, the calibration of the shadow outcome predictor, current autonomy flags, budgets and drive values. It uses no
LLM, no network and no clock (``as_of`` is the timestamp of the latest recorded attempt), changes no state, selection,
gate or threshold, and is not evidence. It is also the contract an external reader (for example the Cognitive_Lab
shadow comparison, H5) may use: schema ``aether-self-model@1``, sorted keys, no secrets.

Usage: ``python -m aether.core.self_model`` prints the JSON; ``--out PATH`` writes it, but never inside
``aether/state`` or ``aether/memory``.
"""
import argparse
import hashlib
import json
from pathlib import Path

import yaml

from aether.core import outcome_predictor
from aether.core.verification_cost import OWNER_VERIFICATION_RUNS_PER_WEEK

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = "aether-self-model@1"
INPUTS = {
    "attempts": "aether/state/test_evolution_trial.json",
    "settings": "aether/config/settings.yaml",
    "drives": "aether/state/homeostasis.json",
}
PROTECTED = ("aether/state", "aether/memory")
LIMITS = (
    "built only from recorded files; a missing or unreadable input is reported as null, never guessed",
    "calibration comes from the shadow outcome predictor and is not evidence of ability",
    "the snapshot grants no authority and changes no setting, selection or gate",
)


def _read(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return None, None
    return text, hashlib.sha256(text.encode("utf-8")).hexdigest()


def _json(text):
    try:
        value = json.loads(text) if text is not None else None
    except ValueError:
        return None
    return value if isinstance(value, dict) else None


def _find(settings, key):
    """First value of ``key`` anywhere in the parsed settings (the file nests it under a section)."""
    if isinstance(settings, dict):
        if key in settings:
            return settings[key]
        for value in settings.values():
            found = _find(value, key)
            if found is not None:
                return found
    return None


def _attempts(record, history):
    by_status, by_target = {}, {}
    for item in history:
        status = str(item.get("status"))
        by_status[status] = by_status.get(status, 0) + 1
        features = item.get("features") if isinstance(item.get("features"), dict) else {}
        target = features.get("target")
        if target:
            row = by_target.setdefault(str(target), {"attempts": 0, "test_validated": 0})
            row["attempts"] += 1
            row["test_validated"] += 1 if status == "test_validated" else 0
    count = record.get("attempt_count") if isinstance(record.get("attempt_count"), int) else None
    ceiling = record.get("max_attempts") if isinstance(record.get("max_attempts"), int) else None
    validated = by_status.get("test_validated", 0)
    return {
        "count": count, "ceiling": ceiling,
        "remaining": ceiling - count if count is not None and ceiling is not None else None,
        "by_status": dict(sorted(by_status.items())), "by_target": dict(sorted(by_target.items())),
        "recorded": len(history), "test_validated_rate": round(validated / len(history), 4) if history else None,
        "last_status": record.get("status"), "last_target": record.get("target"),
    }


def build(root=ROOT):
    root = Path(root)
    texts, digests = {}, {}
    for name, relative in INPUTS.items():
        texts[name], digests[name] = _read(root / relative)
    record = _json(texts["attempts"]) or {}
    try:
        settings = yaml.safe_load(texts["settings"]) if texts["settings"] else None
    except yaml.YAMLError:
        settings = None
    drives = _json(texts["drives"])
    history = outcome_predictor.load_history(root / INPUTS["attempts"])
    paths = _find(settings, "allowed_evolution_paths")
    return {
        "schema": SCHEMA, "mode": "shadow", "evolution_authority": False,
        "as_of": record.get("recorded_at"),
        "sources": {INPUTS[name]: digests[name] for name in sorted(INPUTS)},
        "autonomy": {
            "evolution_enabled": _find(settings, "evolution_enabled"),
            "test_evolution_enabled": _find(settings, "test_evolution_enabled"),
            "max_changed_files": _find(settings, "max_changed_files"),
            "allowed_evolution_paths": len(paths) if isinstance(paths, list) else None,
            "global_evolution_enabled_in_attempt_state": record.get("global_evolution_enabled"),
        },
        "attempts": _attempts(record, history),
        "calibration": outcome_predictor.walk_forward(history),
        "drives": {key: value for key, value in sorted((drives or {}).items()) if key != "updated_at"} if drives else None,
        "budgets": {"verification_runs_per_week": OWNER_VERIFICATION_RUNS_PER_WEEK},
        "limits_of_self_knowledge": list(LIMITS),
    }


def render(snapshot):
    return json.dumps(snapshot, indent=2, sort_keys=True) + "\n"


def write(snapshot, out, root=ROOT):
    """Write the snapshot to ``out``; refuse the protected state and memory directories."""
    target = Path(out).resolve()
    for relative in PROTECTED:
        protected = (Path(root) / relative).resolve()
        if target == protected or protected in target.parents:
            raise ValueError(f"refusing to write the Self-Model inside {relative}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(snapshot), encoding="utf-8")
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default=None)
    args = parser.parse_args(argv)
    snapshot = build()
    if args.out:
        print(write(snapshot, args.out))
    else:
        print(render(snapshot), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
