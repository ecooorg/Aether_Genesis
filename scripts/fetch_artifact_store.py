"""Fetch a data store kept as workflow artifacts (Core C2: ``main`` is the only permanent branch).

The Stage B shadow population and the lab-submission history are no longer branches. Each
run uploads the whole store as an artifact; the next run downloads the newest unexpired
artifact of that name from this repository (``GITHUB_TOKEN`` with Actions read). If none is
left (first run, or 90 days without a run) it falls back to the permanent copy that
``ecooorg/Aether_Lab`` keeps in ``data/`` of its ``main`` (public, read-only, no token).

    python scripts/fetch_artifact_store.py --name genesis-population --out evolution \
        --lab-path data/evolution/genesis

Exit code 0 also when nothing exists yet (an empty folder is a valid empty store).
"""

from __future__ import annotations

import argparse
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from collections.abc import Callable
from pathlib import Path

LAB = "https://github.com/ecooorg/Aether_Lab.git"


def gh(path: str) -> bytes:
    done = subprocess.run(["gh", "api", path], capture_output=True, timeout=180, check=False)
    if done.returncode != 0:
        raise RuntimeError(done.stderr.decode("utf-8", "replace").strip()[:300])
    return done.stdout


def newest_artifact(repository: str, name: str, api: Callable[[str], bytes]) -> dict | None:
    listing = json.loads(api(f"repos/{repository}/actions/artifacts?name={name}&per_page=20"))
    alive = [a for a in listing.get("artifacts", []) if not a.get("expired")]
    alive.sort(key=lambda a: (str(a.get("created_at") or ""), int(a.get("id") or 0)), reverse=True)
    return alive[0] if alive else None


def unpack(blob: bytes, out: Path) -> int:
    count = 0
    with zipfile.ZipFile(io.BytesIO(blob)) as bundle:
        for info in bundle.infolist():
            target = (out / info.filename).resolve()
            if info.is_dir() or not str(target).startswith(str(out.resolve()) + os.sep):
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(bundle.read(info))
            count += 1
    return count


def from_lab(lab_path: str, out: Path) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / "lab"
        steps = (
            [
                "git",
                "clone",
                "-q",
                "--depth",
                "1",
                "--filter=blob:none",
                "--sparse",
                LAB,
                str(clone),
            ],
            ["git", "-C", str(clone), "sparse-checkout", "set", "--no-cone", f"/{lab_path}/"],
        )
        for step in steps:
            if subprocess.run(step, capture_output=True, check=False).returncode != 0:
                return 0
        source = clone / lab_path
        if not source.is_dir():
            return 0
        shutil.copytree(source, out, dirs_exist_ok=True)
        return sum(1 for p in out.rglob("*") if p.is_file())


def fetch(
    repository: str,
    name: str,
    out: Path,
    lab_path: str,
    api: Callable[[str], bytes] = gh,
    lab: Callable[[str, Path], int] = from_lab,
) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    try:
        artifact = newest_artifact(repository, name, api)
        if artifact:
            files = unpack(api(f"repos/{repository}/actions/artifacts/{artifact['id']}/zip"), out)
            return {"source": "artifact", "artifact_id": artifact["id"], "files": files}
    except (RuntimeError, ValueError, zipfile.BadZipFile) as error:
        print(f"artifact {name} not readable ({error}); using the Lab copy")
    files = lab(lab_path, out) if lab_path else 0
    return {"source": "lab" if files else "empty", "files": files}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--name", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--lab-path", default="")
    default_repo = os.environ.get("GITHUB_REPOSITORY", "ecooorg/Aether_Genesis")
    parser.add_argument("--repository", default=default_repo)
    args = parser.parse_args(argv)
    print(json.dumps(fetch(args.repository, args.name, args.out, args.lab_path)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
