"""Verify a Gemini candidate artifact's provenance and static policy without executing it."""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
PROPOSAL_ROOT = REPOSITORY_ROOT / "artifacts" / "candidate-proposals"
SOURCE_ROOT = REPOSITORY_ROOT / "src" / "aether_genesis"
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_ALLOWED_NODES = (
    ast.Module,
    ast.FunctionDef,
    ast.arguments,
    ast.arg,
    ast.Return,
    ast.Assign,
    ast.AugAssign,
    ast.If,
    ast.For,
    ast.While,
    ast.Break,
    ast.Continue,
    ast.Pass,
    ast.Expr,
    ast.Name,
    ast.Load,
    ast.Store,
    ast.Constant,
    ast.BinOp,
    ast.UnaryOp,
    ast.BoolOp,
    ast.Compare,
    ast.IfExp,
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.UAdd,
    ast.USub,
    ast.Not,
    ast.And,
    ast.Or,
    ast.Eq,
    ast.NotEq,
    ast.Lt,
    ast.LtE,
    ast.Gt,
    ast.GtE,
    ast.Is,
    ast.IsNot,
    ast.In,
    ast.NotIn,
    ast.List,
    ast.Tuple,
    ast.Dict,
    ast.Set,
    ast.Subscript,
    ast.Slice,
    ast.Call,
    ast.keyword,
)
_ALLOWED_CALLS = {
    "abs",
    "all",
    "any",
    "bool",
    "dict",
    "float",
    "int",
    "len",
    "list",
    "max",
    "min",
    "range",
    "reversed",
    "round",
    "set",
    "sorted",
    "str",
    "sum",
    "tuple",
    "zip",
}


def _static_source_checks(source: str) -> list[str]:
    """Accept a deliberately small pure-Python subset; reject unknown AST by default."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["python_syntax_valid"]
    if (
        len(tree.body) != 1
        or not isinstance(tree.body[0], ast.FunctionDef)
        or tree.body[0].name != "solve"
        or tree.body[0].decorator_list
        or tree.body[0].returns is not None
        or len(tree.body[0].args.args) != 1
        or tree.body[0].args.posonlyargs
        or tree.body[0].args.kwonlyargs
        or tree.body[0].args.defaults
        or any(item is not None for item in tree.body[0].args.kw_defaults)
        or any(
            arg.annotation is not None
            for arg in (
                *tree.body[0].args.posonlyargs,
                *tree.body[0].args.args,
                *tree.body[0].args.kwonlyargs,
            )
        )
        or tree.body[0].args.vararg is not None
        or tree.body[0].args.kwarg is not None
    ):
        return ["single_undecorated_solve_function"]
    for node in ast.walk(tree):
        if not isinstance(node, _ALLOWED_NODES):
            return ["only_allowlisted_ast_nodes"]
        if isinstance(node, ast.Name) and node.id.startswith("__"):
            return ["dunder_names_absent"]
        if isinstance(node, ast.Call):
            if (
                not isinstance(node.func, ast.Name)
                or node.func.id not in _ALLOWED_CALLS
                or any(keyword.arg is None for keyword in node.keywords)
            ):
                return ["only_allowlisted_builtin_calls"]
    return []


def validate(
    input_path: Path,
    *,
    repository_root: Path = REPOSITORY_ROOT,
) -> dict[str, Any]:
    root = repository_root.resolve()
    proposal_root = (root / "artifacts" / "candidate-proposals").resolve()
    source_root = (root / "src" / "aether_genesis").resolve()
    raw_path = input_path if input_path.is_absolute() else root / input_path
    if raw_path.is_symlink():
        raise ValueError("candidate artifact must not be a symlink")
    path = raw_path.resolve()
    if not path.is_relative_to(proposal_root) or path.is_relative_to(proposal_root / "review"):
        raise ValueError("input must be an artifact under artifacts/candidate-proposals")
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 2_000_000:
        raise ValueError("candidate artifact is missing, symlinked or oversized")
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("candidate artifact must be valid UTF-8 JSON") from None
    if not isinstance(document, dict) or document.get("schema_version") != 1:
        raise ValueError("unsupported candidate artifact schema")
    if (
        document.get("status") != "untrusted_proposal"
        or document.get("execution_performed") is not False
        or document.get("trusted_tree_modified") is not False
        or document.get("promotion_performed") is not False
    ):
        raise ValueError("candidate artifact trust-boundary metadata is invalid")
    source = document.get("candidate_source")
    candidate_digest = document.get("candidate_sha256")
    rationale = document.get("rationale")
    provenance = document.get("provenance")
    if (
        not isinstance(source, str)
        or not source.strip()
        or len(source) > 20_000
        or not isinstance(candidate_digest, str)
        or not _SHA256.fullmatch(candidate_digest)
        or hashlib.sha256(source.encode("utf-8")).hexdigest() != candidate_digest
        or not isinstance(rationale, str)
        or not rationale.strip()
        or len(rationale) > 2000
        or not isinstance(provenance, dict)
    ):
        raise ValueError("candidate source, digest, rationale or provenance is invalid")
    parent_path = provenance.get("parent_path")
    parent_digest = provenance.get("parent_sha256")
    model = provenance.get("model")
    key_slot = provenance.get("key_slot")
    total_tokens = provenance.get("total_tokens")
    if (
        not isinstance(model, str)
        or not model.strip()
        or len(model) > 120
        or not isinstance(key_slot, str)
        or not key_slot.strip()
        or len(key_slot) > 64
        or isinstance(total_tokens, bool)
        or not isinstance(total_tokens, int)
        or total_tokens < 0
        or not isinstance(parent_path, str)
        or not parent_path.startswith("src/aether_genesis/")
        or "\\" in parent_path
        or any(part in {"", ".", ".."} for part in parent_path.split("/"))
        or not isinstance(parent_digest, str)
        or not _SHA256.fullmatch(parent_digest)
    ):
        raise ValueError("candidate parent provenance is invalid")
    raw_parent = root / parent_path
    if raw_parent.is_symlink():
        raise ValueError("candidate parent must not be a symlink")
    parent = raw_parent.resolve()
    if not parent.is_relative_to(source_root) or parent.suffix != ".py" or (not parent.is_file()):
        raise ValueError("candidate parent is outside the trusted source namespace")
    current_parent_digest = hashlib.sha256(
        parent.read_text(encoding="utf-8").encode("utf-8")
    ).hexdigest()
    parent_matches = current_parent_digest == parent_digest
    static_failures = _static_source_checks(source)
    checks = {
        "candidate_digest_matches": True,
        "parent_digest_matches_current_source": parent_matches,
        "candidate_has_single_safe_entrypoint": not static_failures,
        "source_code_executed": False,
        "trusted_source_modified": False,
    }
    return {
        "schema_version": 1,
        "status": "ready_for_independent_ai_review"
        if all(
            checks[key]
            for key in (
                "candidate_digest_matches",
                "parent_digest_matches_current_source",
                "candidate_has_single_safe_entrypoint",
            )
        )
        else "rejected_static_review",
        "candidate_sha256": candidate_digest,
        "parent_path": parent_path,
        "parent_sha256": parent_digest,
        "current_parent_sha256": current_parent_digest,
        "static_failures": static_failures,
        "checks": checks,
        "independent_ai_review_required": True,
        "human_review_required": False,
        "candidate_code_executed": False,
        "candidate_promoted": False,
    }


def run(
    input_path: Path,
    *,
    repository_root: Path = REPOSITORY_ROOT,
) -> int:
    root = repository_root.resolve()
    try:
        report = validate(input_path, repository_root=root)
        proposal = input_path if input_path.is_absolute() else root / input_path
        proposal = proposal.resolve()
        output_root = (root / "artifacts" / "candidate-proposals" / "review").resolve()
        output_root.mkdir(parents=True, exist_ok=True)
        output = output_root / f"{proposal.stem}.review.json"
        temporary = output.with_suffix(".json.tmp")
        temporary.write_text(
            json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(output)
    except (OSError, ValueError) as exc:
        print(f"Candidate static review failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2))
    return 0 if report["status"] == "ready_for_independent_ai_review" else 2


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    return run(args.input)


if __name__ == "__main__":
    raise SystemExit(main())
