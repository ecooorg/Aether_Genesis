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

    def __post_init__(self) -> None:
        if self.environment not in {"development", "test", "research"}:
            raise ValueError("environment must be development, test, or research")
        if self.max_experiment_seconds <= 0:
            raise ValueError("max_experiment_seconds must be positive")
        if self.max_candidate_memory_mb <= 0:
            raise ValueError("max_candidate_memory_mb must be positive")
        if self.max_candidate_processes <= 0:
            raise ValueError("max_candidate_processes must be positive")
        if self.network_access_enabled and not self.candidate_execution_enabled:
            raise ValueError(
                "network access cannot be enabled while candidate execution is disabled"
            )
