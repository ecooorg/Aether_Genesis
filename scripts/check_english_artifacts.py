"""Reject Cyrillic text in repository text files and archived Word documents."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import BadZipFile, ZipFile

TEXT_SUFFIXES = {
    ".py",
    ".md",
    ".rst",
    ".txt",
    ".toml",
    ".yaml",
    ".yml",
    ".json",
    ".ini",
    ".cfg",
    ".sh",
    ".ps1",
    ".html",
    ".css",
    ".js",
    ".ts",
}
CYRILLIC = re.compile(r"[\u0400-\u04FF\u0500-\u052F]")
ARCHIVED_NATIVE_LANGUAGE_SOURCES = frozenset(
    {
        "archive/Comparison_ThreeRepos_vs_Genesis_2026-12-13.md",
        "archive/genesis-analysis-plan.md",
    }
)


def cyrillic_snippets(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if CYRILLIC.search(line)]


def docx_text(path: Path) -> str:
    with ZipFile(path) as archive:
        parts = [
            name
            for name in archive.namelist()
            if name.startswith("word/") and name.endswith(".xml")
        ]
        paragraphs: list[str] = []
        for name in parts:
            root = ET.fromstring(archive.read(name))
            for paragraph in root.iter():
                if paragraph.tag.endswith("}p"):
                    value = "".join(
                        node.text or "" for node in paragraph.iter() if node.tag.endswith("}t")
                    )
                    if value:
                        paragraphs.append(value)
        return "\n".join(paragraphs)


def check_repository(root: Path) -> list[tuple[str, list[str]]]:
    problems: list[tuple[str, list[str]]] = []
    for path in sorted(root.rglob("*")):
        if (
            not path.is_file()
            or ".git" in path.parts
            or ".venv" in path.parts
            or "twin_genesis" in path.parts
            or "twin_revers" in path.parts
            or "arena_target" in path.parts
        ):
            continue
        relative_path = path.relative_to(root).as_posix()
        # Preserve the two Russian-language source analyses verbatim as archival evidence.
        if relative_path in ARCHIVED_NATIVE_LANGUAGE_SOURCES:
            continue
        try:
            if path.suffix.lower() == ".docx":
                content = docx_text(path)
            elif path.suffix.lower() in TEXT_SUFFIXES:
                content = path.read_text(encoding="utf-8")
            else:
                continue
        except (UnicodeDecodeError, BadZipFile, ET.ParseError) as exc:
            problems.append((path.relative_to(root).as_posix(), [f"cannot inspect: {exc}"]))
            continue
        snippets = cyrillic_snippets(content)
        if snippets:
            problems.append((path.relative_to(root).as_posix(), snippets[:500]))
    return problems


if __name__ == "__main__":
    repository = Path(__file__).resolve().parents[1]
    findings = check_repository(repository)
    if findings:
        for filename, lines in findings:
            print(f"Non-English text detected in {filename}")
            for line in lines:
                print(f"  {line}")
        sys.exit(1)
    print("English-language check passed.")
