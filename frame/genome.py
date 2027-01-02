"""The genome: what one generation of the agent is made of, and what the agent may change in it.

    python -m frame.genome genome.json        # is it whole, and do the files it names say what it says?

A candidate is a changed genome beside the parent's, never a copy of everything. The frame reads genomes; the agent proposes
them; which one is the agent is decided by the judge of Aether_Lab alone. This file belongs to the frame: the agent never
changes it. Written by the assistant (outside work).

    {"schema": "aether-genome@1", "generation": 12, "parent": "<digest of the parent's genome>",
     "organs":   {"theories": {"organs/theories/theory.py": "<sha256>"}},
     "pieces":   {"ask": ["f", "own"]},
     "networks": {"reader": {"organs/reader/weights.npz": "<sha256>"}},
     "settings": {"childhood": {"organs/childhood/childhood.json": "<sha256>"}}}
"""

import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

SCHEMA = "aether-genome@1"
NAMED_FILES = ("organs", "networks", "settings")  # name -> {path: sha256}
KEYS = {"schema", "generation", "parent", "pieces", *NAMED_FILES}
DIGEST = re.compile(r"[0-9a-f]{64}")
# What the agent may change, step by step (Aether docs/AGENT_ARCHITECTURE.md, section 5). A step opens when the judge has accepted a
# change of the step before, and opening it is a commit of the assistant with the Owner's knowledge, never of the agent.
STEPS = {
    1: {"pieces"},  # formulas at single places
    2: {"pieces"},  # new formulas and new places for them: the same part of the genome, a richer language
    3: {"pieces", "organs"},  # a whole organ, one at a time
    4: {"pieces", "organs", "networks", "settings"},  # the lessons of its networks
    5: {"pieces", "organs", "networks", "settings", "workshop"},  # the way it looks for changes
}
OPEN = 1  # the step that is open today


def digest(genome: dict) -> str:
    """The name of a genome: the same content has the same name, however it was written down."""
    return hashlib.sha256(json.dumps(genome, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def outside(name: str) -> bool:
    """Does this path leave the folder of the organs? A genome can name nothing of the frame, the checks or the system."""
    path = PurePosixPath(name)
    return path.is_absolute() or ".." in path.parts or len(path.parts) < 3 or path.parts[0] != "organs" or "\\" in name


def faults(genome: dict, root: Path) -> list[str]:
    """Everything that is wrong with a genome whose files lie under `root`; an empty list: it may live."""
    if not isinstance(genome, dict):
        return ["a genome is a table of its parts"]
    out = [f"unknown part: {key}" for key in sorted(set(genome) - KEYS)]
    out += [f"missing part: {key}" for key in sorted(KEYS - set(genome))]
    if genome.get("schema") != SCHEMA:
        out.append(f"schema is not {SCHEMA}")
    if not isinstance(genome.get("generation"), int) or isinstance(genome.get("generation"), bool) or genome["generation"] < 0:
        out.append("generation is not a whole number from 0 on")
    parent = genome.get("parent")
    if parent is not None and not (isinstance(parent, str) and DIGEST.fullmatch(parent)):
        out.append("parent is neither empty nor the digest of a genome")
    if not isinstance(genome.get("pieces"), dict):
        out.append("pieces is not a table")
    for part in NAMED_FILES:
        named = genome.get(part)
        if not isinstance(named, dict):
            out.append(f"{part} is not a table")
            continue
        for name, files in named.items():
            if not isinstance(files, dict) or not files:
                out.append(f"{part}, {name}: names no file")
                continue
            for path, said in files.items():
                out += [f"{part}, {name}: {fault}" for fault in file_faults(path, said, root)]
    return out


def file_faults(path: str, said: str, root: Path) -> list[str]:
    if outside(path):
        return [f"{path} lies outside organs/<name>/"]
    file = root / path
    if not file.is_file() or not file.resolve().is_relative_to(root.resolve() / "organs"):
        return [f"{path} is not there"]
    if hashlib.sha256(file.read_bytes()).hexdigest() != said:
        return [f"{path} is not the file that the genome means"]
    return []


def overreach(parent: dict, child: dict, step: int = OPEN) -> list[str]:
    """What a candidate changed beyond what the agent may change at this step."""
    may, out = STEPS[step], []
    if child.get("parent") != digest(parent):
        out.append("the candidate does not name its parent")
    if child.get("generation") != parent.get("generation", 0) + 1:
        out.append("the candidate is not the next generation")
    for key in sorted((set(parent) | set(child)) - {"parent", "generation"}):
        if parent.get(key) != child.get(key) and key not in may:
            out.append(f"{key} may not be changed at step {step}")
    was, now = parent.get("organs", {}), child.get("organs", {})
    changed = [name for name in {**was, **now} if was.get(name) != now.get(name)]
    if len(changed) > 1:
        out.append(f"more than one organ was changed: {', '.join(sorted(changed))}")
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python -m frame.genome genome.json", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    genome = json.loads(path.read_text(encoding="utf-8"))
    found = faults(genome, path.resolve().parent)
    print("\n".join(found) if found else f"whole: {digest(genome)}")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
