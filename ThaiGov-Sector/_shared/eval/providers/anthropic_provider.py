"""Anthropic Claude provider.

⚠️  CROSS-BORDER DATA TRANSFER WARNING
    This provider sends prompt text (including any TOR / customer / engagement data
    you supply) to Anthropic's servers in the USA. For Thai Government IT projects
    this may violate:
      - DGA Cloud First Classification (Tier 2/3 off-shore prohibition)
      - PDPA section 28-29 + section 41 (cross-border transfer)
      - ระเบียบ ครม. ว่าด้วยการรักษาความมั่นคงปลอดภัยด้านสารสนเทศของหน่วยงานของรัฐ
    Adopter is responsible for compliance review BEFORE first run.
    See `../README.md` § "Data Residency Warning" + `../../../LICENSE.md`.

    Use `ollama` provider (local) for in-country processing — default since v0.5.2.

Install:
    pip install anthropic

Auth:
    export ANTHROPIC_API_KEY="sk-ant-..."
"""
import os
from typing import Optional

from .base import LLMProvider, ProviderError


class AnthropicProvider(LLMProvider):
    """Adapter for Claude models via Anthropic API.

    Cross-border data transfer — see module docstring before use.
    """

    DEFAULT_MODEL = "claude-opus-4-7"
    DATA_RESIDENCY = "US"   # used by runner.py compliance pre-flight (L3)
    CROSS_BORDER = True

    def __init__(self, model: str = None, **kwargs):
        super().__init__(model or self.DEFAULT_MODEL, **kwargs)
        api_key = kwargs.get("api_key") or os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise ProviderError(
                "ANTHROPIC_API_KEY not set. Export it or pass api_key=... in config."
            )
        try:
            from anthropic import Anthropic
        except ImportError as e:
            raise ProviderError("anthropic package not installed: pip install anthropic") from e
        self.client = Anthropic(api_key=api_key)

    def send(self, prompt: str, system: Optional[str] = None) -> str:
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.config.get("max_tokens", 4096),
                system=system or "You are a WWS Framework prompt evaluator. Return strict output per the prompt format.",
                messages=[{"role": "user", "content": prompt}],
            )
            return response.content[0].text
        except Exception as e:
            raise ProviderError(f"Anthropic API call failed: {e}") from e
