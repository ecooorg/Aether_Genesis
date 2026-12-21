"""Deterministic, bounded source-level mutation operators for offline research."""

from __future__ import annotations

import ast
import hashlib
import io
import json
import random
import tokenize
from dataclasses import dataclass

from .generation import CandidateProposal, validate_batch


@dataclass(frozen=True, slots=True)
class _IntegerToken:
    index: int
    start: int
    end: int
    value: int


class DeterministicPythonMutator:
    """Generate bounded single-literal variants without touching repository files.

    This is a simple offline mutation baseline, not a model-backed generator and
    not a source-tree patch applier. Every proposal remains untrusted candidate code.
    """

    generator_id = "aether-genesis.deterministic-python-mutator"
    generator_version = "1.0"

    def __init__(self, *, max_candidates: int = 3, max_candidate_bytes: int = 100_000) -> None:
        if max_candidates <= 0 or max_candidate_bytes <= 0:
            raise ValueError("mutation limits must be positive")
        self.max_candidates = max_candidates
        self.max_candidate_bytes = max_candidate_bytes
        config = {
            "generator_id": self.generator_id,
            "generator_version": self.generator_version,
            "max_candidates": max_candidates,
            "max_candidate_bytes": max_candidate_bytes,
            "operators": ["integer-literal-plus-one", "integer-literal-minus-one"],
        }
        self.configuration_sha256 = hashlib.sha256(
            json.dumps(config, sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest()

    @staticmethod
    def _integer_tokens(source: str) -> list[_IntegerToken]:
        lines = source.splitlines(keepends=True)
        offsets: list[int] = []
        current = 0
        for line in lines:
            offsets.append(current)
            current += len(line)
        if not lines:
            return []
        tokens: list[_IntegerToken] = []
        try:
            generated = tokenize.generate_tokens(io.StringIO(source).readline)
            for token in generated:
                if token.type != tokenize.NUMBER:
                    continue
                try:
                    value = ast.literal_eval(token.string)
                except (SyntaxError, ValueError):
                    continue
                if type(value) is not int:
                    continue
                start_line, start_column = token.start
                end_line, end_column = token.end
                start = offsets[start_line - 1] + start_column
                end = offsets[end_line - 1] + end_column
                tokens.append(_IntegerToken(len(tokens), start, end, value))
        except (tokenize.TokenError, IndentationError) as exc:
            raise ValueError("parent source is not valid tokenizable Python") from exc
        return tokens

    def generate(
        self,
        parent_source: bytes,
        *,
        parent_sha256: str,
        max_candidates: int,
        seed: int,
    ) -> tuple[CandidateProposal, ...]:
        if hashlib.sha256(parent_source).hexdigest() != parent_sha256:
            raise ValueError("parent source does not match the pinned parent digest")
        if seed < 0:
            raise ValueError("mutation seed must be non-negative")
        if max_candidates <= 0 or max_candidates > self.max_candidates:
            raise ValueError("requested candidate count exceeds mutator limit")
        try:
            text = parent_source.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError("Python source must be UTF-8") from exc
        tokens = self._integer_tokens(text)
        operations = [(token, delta) for token in tokens for delta in (-1, 1)]
        random.Random(seed).shuffle(operations)
        proposals: list[CandidateProposal] = []
        seen: set[str] = set()
        for token, delta in operations:
            mutated_text = (
                text[: token.start] + str(token.value + delta) + text[token.end :]
            )
            candidate_source = mutated_text.encode("utf-8")
            if len(candidate_source) > self.max_candidate_bytes:
                continue
            try:
                compile(candidate_source, "<mutated-candidate>", "exec")
            except SyntaxError:
                continue
            digest = hashlib.sha256(candidate_source).hexdigest()
            if digest in seen or digest == parent_sha256:
                continue
            seen.add(digest)
            operator = "plus-one" if delta > 0 else "minus-one"
            proposals.append(
                CandidateProposal(
                    parent_sha256=parent_sha256,
                    candidate_sha256=digest,
                    source=candidate_source,
                    generator_id=self.generator_id,
                    generator_version=self.generator_version,
                    configuration_sha256=self.configuration_sha256,
                    seed=seed,
                    mutation_id=f"integer-literal-{token.index}-{operator}",
                )
            )
            if len(proposals) == max_candidates:
                break
        return validate_batch(
            proposals,
            parent_source=parent_source,
            parent_sha256=parent_sha256,
            max_candidates=max_candidates,
            max_candidate_bytes=self.max_candidate_bytes,
        )
