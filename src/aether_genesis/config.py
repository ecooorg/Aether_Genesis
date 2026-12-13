"""Configuration defaults. No credentials or network integrations are required."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    environment: str = "development"
    candidate_execution_enabled: bool = False
    network_access_enabled: bool = False
    max_experiment_seconds: int = 60
    max_candidate_memory_mb: int = 512
    max_candidate_processes: int = 8
    region: str = "Zurich, Switzerland"
    timezone: str = "Europe/Zurich"
    artifact_language: str = "en"
    chat_languages: tuple[str, ...] = ("ru", "en")
    sandbox_backend: str = "disabled"
    archive_writes_enabled: bool = True

    def __post_init__(self) -> None:
        if self.environment not in {"development", "test", "research"}:
            raise ValueError("environment must be development, test, or research")
        if self.max_experiment_seconds <= 0:
            raise ValueError("max_experiment_seconds must be positive")
        if self.max_candidate_memory_mb <= 0:
            raise ValueError("max_candidate_memory_mb must be positive")
        if self.max_candidate_processes <= 0:
            raise ValueError("max_candidate_processes must be positive")
        if self.timezone != "Europe/Zurich":
            raise ValueError("project timezone is fixed to Europe/Zurich")
        if self.artifact_language != "en":
            raise ValueError("application and artifact language is fixed to English")
        if not self.chat_languages or any(
            language not in {"ru", "en"} for language in self.chat_languages
        ):
            raise ValueError("chat languages must be Russian and/or English")
        if self.sandbox_backend not in {"disabled", "docker-rootless"}:
            raise ValueError("unsupported sandbox_backend")
        if self.network_access_enabled and not self.candidate_execution_enabled:
            raise ValueError(
                "network access cannot be enabled while candidate execution is disabled"
            )
