#!/usr/bin/env python3
"""Check a ready-made injection on published tasks before it is queued. Never run by a workflow.

It runs the injected code, so use it only for injections written and read by the one who runs it.
Code written by the generators runs only in the Lab's isolated exam.

It fails when the changed solver raises, is much slower than the current one, or answers every task
as before. It reads no exam code and no exam tasks.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_SLOWDOWN = 1.25

SOLVE = """
import json, sys, time
sys.dont_write_bytecode = True
sys.path[:0] = [sys.argv[1] + "/scripts", sys.argv[1] + "/src"]
import lab_submit

tasks = json.load(open(sys.argv[2], encoding="utf-8"))["tasks"]
answers, started = {}, time.process_time()
for name, task in sorted(tasks.items()):
    if task.get("kind") != "speed":
        answers[name] = lab_submit.solve(dict(task, examples=task["examples"][:3]))
print(json.dumps({"seconds": time.process_time() - started, "answers": answers}))
"""


def measure(twin: Path, tasks: Path) -> dict:
    done = subprocess.run(
        [sys.executable, "-c", SOLVE, str(twin), str(tasks.resolve())],
        capture_output=True,
        text=True,
        timeout=1800,
        cwd=twin,
    )
    if done.returncode:
        raise SystemExit(f"FAIL: the solver raised\n{done.stderr[-2000:]}")
    return json.loads(done.stdout.splitlines()[-1])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("injection", type=Path)
    parser.add_argument("tasks", type=Path, help="published tasks.json of the Lab ledger")
    args = parser.parse_args()
    sys.path.insert(0, str(ROOT / "scripts"))
    import twin_round

    with tempfile.TemporaryDirectory() as tmp:
        old, new = Path(tmp) / "old", Path(tmp) / "new"
        for copy in (old, new):
            shutil.copytree(ROOT / "twin_genesis", copy)
        made = json.loads(args.injection.read_text(encoding="utf-8"))
        for path, text in twin_round.apply_injection(made, new)[1].items():
            (new / path).parent.mkdir(parents=True, exist_ok=True)
            (new / path).write_text(text, encoding="utf-8")
        before, after = measure(old, args.tasks), measure(new, args.tasks)
    ratio = after["seconds"] / max(before["seconds"], 0.001)
    changed = sum(before["answers"][k] != after["answers"][k] for k in before["answers"])
    print(f"time x{ratio:.2f} (limit x{MAX_SLOWDOWN}), answers changed on {changed} tasks")
    if ratio > MAX_SLOWDOWN or not changed:
        print("FAIL")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
