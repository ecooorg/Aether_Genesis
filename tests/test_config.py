from __future__ import annotations

import pytest

from aether_genesis.config import Settings


def test_project_locale_defaults_are_explicit() -> None:
    settings = Settings()
    assert settings.region == "Zurich, Switzerland"
    assert settings.timezone == "Europe/Zurich"
    assert settings.artifact_language == "en"
    assert settings.chat_languages == ("ru", "en")
    assert settings.sandbox_backend == "disabled"


def test_project_locale_rejects_non_english_artifacts() -> None:
    with pytest.raises(ValueError, match="English"):
        Settings(artifact_language="ru")


def test_project_locale_rejects_unsupported_chat_language() -> None:
    with pytest.raises(ValueError, match="chat languages"):
        Settings(chat_languages=("de",))
