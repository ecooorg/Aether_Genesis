"""Provider adapters for optional external research services."""

from .gemini import GeminiClient, GeminiRequestError, GeminiResult

__all__ = ["GeminiClient", "GeminiRequestError", "GeminiResult"]
