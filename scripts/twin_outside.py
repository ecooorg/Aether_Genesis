#!/usr/bin/env python3
"""Ideas from outside the agent: the request, the brief for the outside model, and the queue.

``twin_generations/outside.json`` is the meeting point. The Control Center opens a request there;
Gemini, a chat assistant or the Owner adds ideas as plain text. The experiment loop gives a queued
idea one whole cycle of its own, in place of the generator's idea, and the same exam judges it.
Nothing here writes or runs candidate code.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import twin_ideas  # noqa: E402
import twin_round  # noqa: E402

QUEUE = "twin_generations/outside.json"
BRIEF = "twin_generations/outside_brief.md"
MAX_TEXT = 1000
HOW_TO_ANSWER = (
    "Read outside_brief.md. Append up to 3 objects {id, component, text, from} to ideas "
    "(a new id, plain words, no code), set request.status to 'answered', commit to main."
)
SCHEMA: dict[str, Any] = {
    "type": "OBJECT",
    "properties": {
        "ideas": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {"component": {"type": "STRING"}, "text": {"type": "STRING"}},
                "required": ["component", "text"],
            },
        }
    },
    "required": ["ideas"],
}


def components() -> dict[str, tuple[str, ...]]:
    """Exam part -> files an idea for it may change."""
    return {
        name: (paths,) if isinstance(paths, str) else tuple(paths)
        for name, paths in twin_ideas.PLACES.items()
    }


def load(root: Path) -> dict[str, Any]:
    path = root / QUEUE
    data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return {"how_to_answer": HOW_TO_ANSWER, "request": {"status": "none"}, "ideas": []} | data


def save(root: Path, data: dict[str, Any]) -> None:
    path = root / QUEUE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def add(data: dict[str, Any], rows: list[dict[str, Any]], source: str, key: str) -> int:
    added = 0
    for row in rows[:3]:
        text = str(row.get("text", "")).strip()[:MAX_TEXT]
        component = row.get("component")
        if text and component in components():
            added += 1
            data["ideas"].append(
                {"id": f"o{key}-{added}", "component": component, "text": text, "from": source}
            )
    del data["ideas"][:-30]
    if added:
        data["request"]["status"] = "answered"
    return added


def pasted(text: str, fallback: str) -> list[dict[str, str]]:
    """One idea per paragraph; a paragraph may start with the exam part and a colon."""
    rows = []
    for block in text.replace("\r", "").split("\n\n"):
        head, colon, rest = block.strip().partition(":")
        name = head.strip().strip("*#- ").lower()
        if colon and name in components():
            rows.append({"component": name, "text": " ".join(rest.split())})
        elif block.strip():
            rows.append({"component": fallback, "text": " ".join(block.split())})
    return rows


def brief(agent: str, root: Path, context: dict[str, Any]) -> str:
    twin = root / ("twin_genesis" if agent == "genesis" else "twin_revers")
    sources = twin_round.read_sources(twin)
    files = "\n\n".join(
        f"FILE {path}\n{twin_round.excerpt(sources[path], symbols)}\nEND FILE"
        for path, symbols in twin_ideas.surfaces()
        if path in sources
    )
    # "x[i](y)" in code reads as a Markdown link to the documentation checks
    files = files.replace("](", "] (")
    parts = "\n".join(f"- {name}: {', '.join(paths)}" for name, paths in components().items())
    return (
        f"# Ideas wanted for the {agent} twin\n\n"
        "A copy of an agent is improved one small change at a time. Each change is judged by an "
        "exam on tasks nobody sees. Propose up to 3 different ideas that could raise a score, in "
        "plain words, no code. One paragraph per idea, starting with the exam part and a colon, "
        "for example `" + next(iter(components())) + ": try ...`.\n\n"
        f"## Exam parts and the files an idea may change\n{parts}\n\n"
        "## Latest scores (original and copy) and recent attempts\n"
        f"```json\n{json.dumps(context, indent=1)[:6000]}\n```\n\n"
        f"## Code\n\n{files}\n"
    )


def run(
    agent: str,
    action: str,
    root: Path,
    key: str,
    how: str = "",
    text: str = "",
    idea: str = "",
    context: dict[str, Any] | None = None,
    generate: twin_round.Generate | None = None,
) -> int:
    data = load(root)
    context = context or {}
    if action == "drop":
        data["ideas"] = [row for row in data["ideas"] if row.get("id") != idea]
    elif action == "add":
        fallback = context.get("weakest")
        fallback = fallback if fallback in components() else next(iter(components()))
        add(data, pasted(text, fallback), "owner", key)
    elif action == "ask":
        wanted = brief(agent, root, context)
        (root / BRIEF).parent.mkdir(parents=True, exist_ok=True)
        (root / BRIEF).write_text(wanted, encoding="utf-8")
        data["request"] = {"id": key, "status": "open", "how": how}
        save(root, data)  # the request stays open if the model below fails
        if how == "gemini" and generate:
            answer, _ = generate(wanted)
            found = json.loads(answer[answer.find("{") : answer.rfind("}") + 1])
            add(data, found.get("ideas", []), "Gemini", key)
    else:
        raise SystemExit("unknown action")
    save(root, data)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("genesis", "reverse"), required=True)
    parser.add_argument("--action", choices=("ask", "add", "drop"), required=True)
    parser.add_argument("--key", required=True)
    parser.add_argument("--how", default="")
    parser.add_argument("--text", default="")
    parser.add_argument("--idea", default="")
    parser.add_argument("--context", default="")
    args = parser.parse_args()
    if not args.key.isalnum():
        parser.error("key must be alphanumeric")
    generate = None
    if args.action == "ask" and args.how == "gemini":
        generate = twin_round.model(args.agent, SCHEMA)
    context = json.loads(args.context) if args.context.strip() else {}
    return run(
        args.agent,
        args.action,
        ROOT,
        args.key,
        args.how,
        args.text,
        args.idea,
        context,
        generate,
    )


if __name__ == "__main__":
    raise SystemExit(main())
