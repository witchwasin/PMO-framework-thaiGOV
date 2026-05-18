"""Abstract base class for LLM providers."""
from abc import ABC, abstractmethod
from typing import Optional


class LLMProvider(ABC):
    """Base class — every provider must implement send().

    Subclass must declare two compliance attributes (read by runner.py
    pre-flight check at L3):

        DATA_RESIDENCY = "LOCAL" | "TH" | "US" | "EU" | "UNKNOWN"
        CROSS_BORDER = True | False

    Defaults below assume worst-case (unknown + cross-border) — safe-by-default.
    Override in subclass per actual data path.
    """

    DEFAULT_MODEL = "unset"
    DATA_RESIDENCY = "UNKNOWN"   # conservative default for unknown adapters
    CROSS_BORDER = True

    def __init__(self, model: str, **kwargs):
        self.model = model
        self.config = kwargs

    @abstractmethod
    def send(self, prompt: str, system: Optional[str] = None) -> str:
        """Submit prompt + optional system message → return text response.

        Raises:
            ProviderError: if API call fails (network, auth, rate limit)
        """
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(model={self.model!r})"


class ProviderError(Exception):
    """Raised when an LLM provider fails."""
