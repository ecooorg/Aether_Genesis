from __future__ import annotations

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from scripts.check_english_artifacts import check_repository, cyrillic_snippets


def _russian_sample() -> str:
    return "".join(chr(code) for code in (0x0426, 0x044E, 0x0440, 0x0438, 0x0445))


def test_cyrillic_detector_ignores_english_and_detects_russian() -> None:
    russian = _russian_sample()
    assert cyrillic_snippets("English documentation\n") == []
    assert cyrillic_snippets(f"Region: {russian}\n") == [f"Region: {russian}"]


def test_repository_language_check_reads_docx_paragraphs(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# English\n", encoding="utf-8")
    document = tmp_path / "legacy.docx"
    russian = _russian_sample()
    with ZipFile(document, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr(
            "word/document.xml",
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            f"<w:body><w:p><w:r><w:t>{russian}</w:t></w:r></w:p></w:body></w:document>",
        )
    findings = check_repository(tmp_path)
    assert findings[0][0] == "legacy.docx"
    assert russian in findings[0][1][0]



def test_repository_language_check_preserves_native_language_source_analyses(
    tmp_path: Path,
) -> None:
    archive = tmp_path / "archive"
    archive.mkdir()
    russian = _russian_sample()
    (archive / "Comparison_ThreeRepos_vs_Genesis_2026-12-13.md").write_text(
        f"# Source analysis\\n{russian}\\n", encoding="utf-8"
    )
    (archive / "genesis-analysis-plan.md").write_text(
        f"# Source plan\\n{russian}\\n", encoding="utf-8"
    )
    assert check_repository(tmp_path) == []
