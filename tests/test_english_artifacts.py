from __future__ import annotations

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from scripts.check_english_artifacts import check_repository, cyrillic_snippets


def test_cyrillic_detector_ignores_english_and_detects_russian() -> None:
    assert cyrillic_snippets("English documentation\n") == []
    assert cyrillic_snippets("Region: Цюрих\n") == ["Region: Цюрих"]


def test_repository_language_check_reads_docx_paragraphs(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# English\n", encoding="utf-8")
    document = tmp_path / "legacy.docx"
    russian_text = "".join(chr(code) for code in (0x0420, 0x0443, 0x0441, 0x0441, 0x043A, 0x0438, 0x0439))
    with ZipFile(document, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr(
            "word/document.xml",
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:body><w:p><w:r><w:t>{russian_text}</w:t></w:r></w:p></w:body></w:document>',
        )
    findings = check_repository(tmp_path)
    assert findings[0][0] == "legacy.docx"
    assert russian_text in findings[0][1][0]
