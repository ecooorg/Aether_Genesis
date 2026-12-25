#!/usr/bin/env python3
"""One candidate of the twin experiment: the agent's generator has an idea, a model writes the code.

The generator (``twin_ideas``) is the agent's own mechanism and keeps its memory in
``twin_generations/ideas.json``. The model only turns the idea into find/replace edits of the listed
twin files. Nothing is executed or applied to a twin here: the result is an inert candidate snapshot
for Lab's exam.

An injection is the one exception to the model writing the code: ready-made changes from an outside
model, kept in ``twin_generations/injections/<id>.json`` and queued like an outside idea (Owner
decision 2026-12-25). They become the same inert candidate and face the same exam.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import shutil
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import twin_ideas  # noqa: E402
from siie.apply_tree_candidate import prepare  # noqa: E402

WHOLE_FILE_LIMIT = 32 * 1024
MAX_EDITS = 5
MAX_EDIT_BYTES = 6000
LEDGER = "twin_generations/ideas.json"
INJECTIONS = "twin_generations/injections"
NO_EFFECT = (
    "Your previous change left every score exactly as before, so the new code was probably never "
    "reached. Make sure this change runs when the existing public functions are called."
)
SCHEMA: dict[str, Any] = {
    "type": "OBJECT",
    "properties": {
        "rationale": {"type": "STRING"},
        "edits": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "path": {"type": "STRING"},
                    "find": {"type": "STRING"},
                    "replace": {"type": "STRING"},
                },
                "required": ["path", "find", "replace"],
            },
        },
    },
    "required": ["rationale", "edits"],
}
Generate = Callable[[str], tuple[str, int]]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def excerpt(text: str, symbols: tuple[str, ...]) -> str:
    """A small file whole, otherwise the source of the named top-level definitions."""
    if len(text.encode()) <= WHOLE_FILE_LIMIT or not symbols:
        return text[:WHOLE_FILE_LIMIT]
    parts = [
        ast.get_source_segment(text, node) or ""
        for node in ast.parse(text).body
        if getattr(node, "name", None) in symbols
    ]
    return "\n\n".join(parts)[:WHOLE_FILE_LIMIT]


def read_sources(twin: Path) -> dict[str, str]:
    """Full text of every file the generator may point at, as listed in the twin manifest."""
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    listed = {row["path"] for row in manifest["files"]}
    return {
        path: (twin / path).read_text(encoding="utf-8")
        for path, _ in twin_ideas.surfaces()
        if path in listed
    }


def build_prompt(idea: dict[str, Any], shown: dict[str, str], hint: str = "") -> str:
    files = "\n\n".join(f"FILE {path}\n{text}\nEND FILE" for path, text in shown.items())
    return (
        "You write code for an idea that another program (an agent) thought of. "
        "Stay with that idea: do not replace it with a better one of your own. "
        "The change is tested on tasks you never see.\n"
        f"IDEA: {idea['text']}\n"
        + (f"{hint}\n" if hint else "")
        + "Rules: answer as JSON {rationale, edits:[{path, find, replace}]}. At most "
        f"{MAX_EDITS} edits. Each find is copied exactly from the file shown "
        "and occurs there once. "
        "New code must be called from the existing public functions, or it changes nothing. "
        "Keep every public name, signature and return shape. Standard library only, deterministic, "
        "no network, no files, no secrets.\n\n" + files
    )


def apply_answer(answer: str, sources: dict[str, str]) -> tuple[str, dict[str, str]]:
    """The rationale and the changed files; raises ValueError when the edits cannot be applied."""
    start, end = answer.find("{"), answer.rfind("}")
    data = json.loads(answer[start : end + 1])
    edits = data.get("edits")
    if not isinstance(edits, list) or not 0 < len(edits) <= MAX_EDITS:
        raise ValueError("edit count outside bounds")
    changed: dict[str, str] = {}
    for edit in edits:
        path, find, replace = edit.get("path"), edit.get("find"), edit.get("replace")
        if path not in sources:
            raise ValueError(f"edit outside the offered files: {path}")
        if not isinstance(find, str) or not isinstance(replace, str) or not find or find == replace:
            raise ValueError("empty or unchanged edit")
        if max(len(find.encode()), len(replace.encode())) > MAX_EDIT_BYTES:
            raise ValueError("edit too large")
        text = changed.get(path, sources[path])
        if text.count(find) != 1:
            raise ValueError(f"find text does not occur exactly once in {path}")
        changed[path] = text.replace(find, replace, 1)
    for path, text in changed.items():
        ast.parse(text, filename=path)
    return str(data.get("rationale", ""))[:600], changed


def write_code(
    prompt: str, sources: dict[str, str], generate: Generate, report: dict[str, Any]
) -> tuple[str, dict[str, str]]:
    """The model's code for the idea, with one chance to repair an answer that cannot be applied."""
    ask = prompt
    for attempt in (1, 2):
        answer, tokens = generate(ask)
        report["tokens"] = report.get("tokens", 0) + tokens
        try:
            return apply_answer(answer, sources)
        except (ValueError, SyntaxError) as error:
            if attempt == 2:
                raise
            note = f"Your previous answer could not be applied: {error}."
            note += " Answer again, complete and valid."
            ask = f"{prompt}\n\n{note}"
    raise AssertionError("unreachable")


def injection(root: Path, ident: str) -> dict[str, Any] | None:
    """The ready-made change queued under this id, if there is one."""
    if not (ident.startswith("inj-") and ident.replace("-", "").isalnum()):
        return None
    path = root / INJECTIONS / f"{ident}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def apply_injection(made: dict[str, Any], twin: Path) -> tuple[str, dict[str, str]]:
    """New files and exact edits of listed ones; raises ValueError when the twin has moved on."""
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    listed = {row["path"] for row in manifest["files"]}
    changed: dict[str, str] = {}
    for change in made["changes"]:
        path = change["path"]
        if "content" in change:
            if path in listed:
                raise ValueError(f"the new file already exists: {path}")
            changed[path] = change["content"]
            continue
        if path not in listed:
            raise ValueError(f"no such twin file: {path}")
        text = (twin / path).read_text(encoding="utf-8")
        for edit in change["edits"]:
            if text.count(edit["find"]) != 1:
                raise ValueError(f"find text does not occur exactly once in {path}")
            text = text.replace(edit["find"], edit["replace"], 1)
        changed[path] = text
    for path, text in changed.items():
        ast.parse(text, filename=path)
    return str(made.get("rationale", ""))[:600], changed


def proposal(
    agent: str, task_id: str, twin: Path, changed: dict[str, str], why: str
) -> dict[str, Any]:
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    hashes = {row["path"]: row["sha256"] for row in manifest["files"]}

    def tree(rows: dict[str, str]) -> str:
        return sha(json.dumps(sorted(rows.items()), separators=(",", ":")).encode())

    changes = [
        {
            "operation": "update" if path in hashes else "create",
            "path": path,
            "parent_sha256": hashes.get(path),
            "content": text,
            "candidate_sha256": sha(text.encode()),
        }
        for path, text in sorted(changed.items())
    ]
    after = hashes | {row["path"]: row["candidate_sha256"] for row in changes}
    return {
        "schema": "sei-tree-candidate@1",
        "task_id": task_id,
        "package_id": "twin-loop",
        "executor": agent,
        "target": agent,
        "twin": "twin_genesis" if agent == "genesis" else "twin_revers",
        "parent_tree_sha256": tree(hashes),
        "candidate_tree_sha256": tree(after),
        "changes": changes,
        "rationale": why,
        "trust": {
            "candidate_executed": False,
            "twin_modified": False,
            "live_source_modified": False,
            "independent_lab_review_required": True,
            "promotion": False,
        },
    }


def outcome_words(feedback: dict[str, Any]) -> str:
    if feedback.get("status") in ("IMPROVED", "PASSED"):
        return "raised a score and passed"
    if feedback.get("status") == "NO_EFFECT":
        return "no score moved (probably never reached)"
    gains = [c.get("gain") or 0 for c in feedback.get("components", {}).values()]
    return "made a score worse" if gains and min(gains) < 0 else "no measurable gain"


def remember(ledger: dict[str, Any], feedback: dict[str, Any]) -> None:
    """A short journal of judged changes, so a refused one is not simply written again."""
    row = {
        "path": feedback.get("path"),
        "what": str(feedback.get("why", ""))[:160],
        "outcome": outcome_words(feedback),
    }
    ledger["journal"] = [*ledger.get("journal", []), row][-20:]


def lessons(ledger: dict[str, Any], path: str) -> str:
    rows = [row for row in ledger.get("journal", []) if row["path"] == path][-3:]
    if not rows:
        return ""
    listed = "; ".join(f"'{row['what']}' -> {row['outcome']}" for row in rows)
    return f"Earlier changes of this file: {listed}. Do something different."


def outside_idea(wanted: dict[str, Any], sources: dict[str, str]) -> dict[str, Any]:
    """A queued idea from outside, placed in a file that idea may change."""
    places = twin_ideas.PLACES[wanted["component"]]
    places = (places,) if isinstance(places, str) else places
    offered = [path for path in places if path in sources]
    path = wanted.get("path") if wanted.get("path") in offered else offered[0]
    return {
        "id": str(wanted["id"])[:40],
        "path": path,
        "component": wanted["component"],
        "text": str(wanted["text"])[:1000],
        "source": "outside",
        "from": str(wanted.get("from", ""))[:60],
    }


def run_round(
    agent: str,
    round_id: str,
    feedback: dict[str, Any] | None,
    root: Path,
    generate: Generate,
    outside: dict[str, Any] | None = None,
) -> dict[str, Any]:
    twin = root / ("twin_genesis" if agent == "genesis" else "twin_revers")
    ledger_path = root / LEDGER
    ledger = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.is_file() else {}
    if feedback:
        twin_ideas.learn(ledger, feedback)
        remember(ledger, feedback)
        ledger["hint"] = NO_EFFECT if feedback.get("status") == "NO_EFFECT" else ""
    sources = read_sources(twin)
    if outside:
        idea = outside_idea(outside, sources)
        ledger["outside_used"] = [*ledger.get("outside_used", []), idea["id"]][-100:]
        twin_ideas.expect(ledger, idea)
    else:
        idea = twin_ideas.propose(ledger, sources)
    report: dict[str, Any] = {"round_id": round_id, "agent": agent, "idea": idea}
    ready = injection(root, idea["id"]) if outside else None
    if ready:
        idea["source"] = "injected"
    try:
        if ready:
            why, changed = apply_injection(ready, twin)
        else:
            shown = {
                path: excerpt(sources[path], symbols)
                for path, symbols in twin_ideas.surfaces()
                if path == idea["path"]
            }
            only = {idea["path"]: sources[idea["path"]]}
            prompt = build_prompt(
                idea, shown, f"{ledger.get('hint', '')} {lessons(ledger, idea['path'])}".strip()
            )
            why, changed = write_code(prompt, only, generate, report)
        task_id = f"{agent[0].upper()}-{round_id}"
        made = proposal(agent, task_id, twin, changed, why)
        folder = root / "out" / "sei-proposals"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{task_id}.json"
        path.write_text(json.dumps(made, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        candidate = root / "artifacts" / "siie-candidates" / task_id
        shutil.rmtree(candidate, ignore_errors=True)
        prepare(path, root, candidate, agent)
        report |= {
            "status": "candidate",
            "task_id": task_id,
            "rationale": why,
            "files": sorted(changed),
            "tree": made["candidate_tree_sha256"],
        }
    except Exception as error:  # a failed candidate is a result of the round, not a crash
        report |= {"status": "no_candidate", "reason": f"{type(error).__name__}: {error}"[:300]}
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(json.dumps(ledger, sort_keys=True, indent=1) + "\n", encoding="utf-8")
    out = root / "out"
    out.mkdir(exist_ok=True)
    (out / "round.json").write_text(json.dumps(report, sort_keys=True) + "\n", encoding="utf-8")
    return report


def model(agent: str, schema: dict[str, Any] = SCHEMA) -> Generate:
    if agent == "genesis":
        sys.path.insert(0, str(ROOT / "src"))
        from aether_genesis.providers import GeminiClient

        client = GeminiClient.from_environment()

        def ask(prompt: str) -> tuple[str, int]:
            made = client.generate(
                prompt, strong=True, response_mime_type="application/json", response_schema=schema
            )
            return made.text, made.total_tokens

        return ask
    sys.path.insert(0, str(ROOT))
    from aether.llm import gemini_client

    def ask_reverse(prompt: str) -> tuple[str, int]:
        before = gemini_client._TOKENS_THIS_PULSE
        text = gemini_client.generate(prompt, deep=True, response_schema=schema)
        return text, gemini_client._TOKENS_THIS_PULSE - before

    return ask_reverse


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("genesis", "reverse"), required=True)
    parser.add_argument("--round-id", required=True)
    parser.add_argument("--feedback", default="")
    parser.add_argument("--outside", default="")
    args = parser.parse_args()
    if not args.round_id.isalnum():
        parser.error("round id must be alphanumeric")
    feedback = json.loads(args.feedback) if args.feedback.strip() else None
    outside = json.loads(args.outside) if args.outside.strip() else None
    report = run_round(args.agent, args.round_id, feedback, ROOT, model(args.agent), outside)
    print(json.dumps({key: report.get(key) for key in ("status", "reason", "task_id", "tokens")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
