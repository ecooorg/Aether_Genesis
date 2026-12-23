"""Rebuild only supplemental twin hashes from pinned source-only snapshot files."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "twin_revers": ("ecooorg/Aether_Reverse", "39c6ea656b82a90f4723ed7f06380dd1ffae5c57"),
    "twin_genesis": ("ecooorg/Aether_Genesis", "5755a0b4ecef0b6f347b97d95e42aca748ccc251"),
}


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def main() -> int:
    changed = []
    for name, (repository, revision) in EXPECTED.items():
        root = ROOT / name
        manifest_path = root / "MANIFEST.json"
        if manifest_path.is_symlink() or not manifest_path.is_file():
            raise SystemExit(f"missing or unsafe {name}/MANIFEST.json")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if (
            manifest.get("source_repository") != repository
            or manifest.get("source_commit") != revision
        ):
            raise SystemExit(f"{name}: source pin mismatch")
        rows = manifest.get("files")
        if not isinstance(rows, list) or not rows:
            raise SystemExit(f"{name}: invalid file inventory")
        total = 0
        seen = set()
        for row in rows:
            relative = Path(str(row.get("path", "")))
            if (
                relative.is_absolute()
                or not relative.parts
                or any(part in {"", ".", ".."} for part in relative.parts)
            ):
                raise SystemExit(f"{name}: unsafe path")
            if relative.as_posix() in seen:
                raise SystemExit(f"{name}: duplicate path")
            seen.add(relative.as_posix())
            file_path = root / relative
            if file_path.is_symlink() or not file_path.is_file():
                raise SystemExit(f"{name}: missing or unsafe {relative}")
            size = file_path.stat().st_size
            if size != row.get("bytes"):
                raise SystemExit(f"{name}: byte count mismatch for {relative}")
            actual = digest(file_path)
            if row.get("sha256") is None:
                row["sha256"] = actual
                changed.append(f"{name}/{relative}")
            elif row.get("sha256") != actual:
                raise SystemExit(f"{name}: SHA-256 mismatch for {relative}")
            total += size
        if total != manifest.get("total_bytes"):
            raise SystemExit(f"{name}: total byte count mismatch")
        if total > 20 * 1024 * 1024:
            raise SystemExit(f"{name}: snapshot exceeds 20 MiB")
        if changed:
            temporary = manifest_path.with_suffix(".json.tmp")
            temporary.write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )
            os.replace(temporary, manifest_path)
    print(json.dumps({"status": "verified", "hashes_completed": changed}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
