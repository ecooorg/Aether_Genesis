"""Apply one candidate to its twin, only with proof from Lab that it behaves better.

Nothing here executes candidate code. Two Lab verdicts are required: the static one
(``lab-siie-independent-verdict@1``) and a behavior one (``lab-siie-behavior-verdict@1``,
status ``IMPROVED``), both bound to the exact parent and candidate trees. The
promotion stays pending (``twin_receipts``) until Lab has checked the resulting twin again.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import uuid
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
import twin_receipts  # noqa: E402
from siie.apply_tree_candidate import prepare  # noqa: E402
from source_size_guard import check  # noqa: E402


class PromotionRefused(ValueError):
    pass


def _require(verdict: dict, schema: str, status: str, proposal: dict) -> None:
    if verdict.get("schema") != schema or verdict.get("status") != status:
        raise PromotionRefused(f"missing {schema} with status {status}")
    for key in ("twin", "task_id", "package_id", "parent_tree_sha256", "candidate_tree_sha256"):
        if verdict.get(key) != proposal.get(key):
            raise PromotionRefused(f"{schema}: {key} does not match the proposal")


def promote(
    root: Path,
    proposal_path: Path,
    static: dict,
    behavior: dict,
    size_check: Callable[..., dict] = check,
) -> dict:
    proposal = json.loads(proposal_path.read_text(encoding="utf-8"))
    _require(static, "lab-siie-independent-verdict@1", "VALIDATED_FOR_SANDBOX", proposal)
    _require(behavior, "lab-siie-behavior-verdict@1", "IMPROVED", proposal)
    if twin_receipts.pending(root, proposal["twin"]):
        raise PromotionRefused("an earlier promotion still waits for its post-check")
    changes = proposal.get("changes") or []
    for change in changes:
        if change.get("operation") == "delete":
            raise PromotionRefused("deletions are not promoted")
        # An existing test must not be rewritten by the change it is supposed to judge.
        if change.get("operation") == "update" and str(change.get("path", "")).startswith("tests/"):
            raise PromotionRefused(f"candidate rewrites an existing test: {change['path']}")
    scratch = root / "artifacts/siie-candidates" / f".promote-{uuid.uuid4().hex}"
    try:
        # prepare() re-checks paths, syntax, the parent tree and the candidate tree.
        prepare(proposal_path, root, scratch, proposal.get("executor"))
        twin = root / proposal["twin"]
        manifest_path = twin / "MANIFEST.json"
        original_manifest = manifest_path.read_bytes()
        manifest = json.loads(original_manifest)
        rows = {row["path"]: row for row in manifest["files"]}
        originals: dict[Path, bytes | None] = {}
        try:
            for change in changes:
                name = change["path"]
                data = (scratch / name).read_bytes()
                target = twin / name
                originals[target] = target.read_bytes() if target.is_file() else None
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                row = rows.setdefault(name, {"path": name})
                row["bytes"], row["sha256"] = len(data), hashlib.sha256(data).hexdigest()
            manifest["files"] = [rows[key] for key in sorted(rows)]
            manifest["total_bytes"] = sum(row["bytes"] for row in manifest["files"])
            manifest_path.write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8",
            )
            size = size_check(require_data=False)
            if not size["ok"]:
                raise PromotionRefused("size ceiling: " + "; ".join(size["reasons"]))
            twin_receipts.write(root, proposal)
        except Exception:
            for target, data in originals.items():
                if data is None:
                    target.unlink(missing_ok=True)
                else:
                    target.write_bytes(data)
            manifest_path.write_bytes(original_manifest)
            raise
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return {"status": "promoted", "twin": proposal["twin"], "files": [c["path"] for c in changes]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposal", type=Path, required=True)
    parser.add_argument("--static-verdict", type=Path, required=True)
    parser.add_argument("--behavior-verdict", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = promote(
            ROOT, args.proposal.resolve(),
            json.loads(args.static_verdict.read_text(encoding="utf-8")),
            json.loads(args.behavior_verdict.read_text(encoding="utf-8")),
        )
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({"status": "refused", "reason": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
