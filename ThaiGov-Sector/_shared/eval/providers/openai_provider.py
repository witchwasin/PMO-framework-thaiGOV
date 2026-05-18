"""OpenAI GPT provider.

⚠️  CROSS-BORDER DATA TRANSFER WARNING
    This provider sends prompt text (including any TOR / customer / engagement data
    you supply) to OpenAI's servers in the USA. For Thai Government IT projects
    this may violate:
      - DGA Cloud First Classification (Tier 2/3 off-shore prohibition)
      - PDPA section 28-29 + section 41 (cross-border transfer)
      - ระเบียบ ครม. ว่าด้วยการรักษาความมั่นคงปลอดภัยด้านสารสนเทศของหน่วยงานของรัฐ
    Adopter is responsible for compliance review BEFORE first run.
    See `../README.md` § "Data Residency Warning" + `../../../LICENSE.md`.

    Use `ollama` provider (local) for in-country processing — default since v0.5.2.
    For LiteLLM proxy / Azure OpenAI in-Thailand-region, set base_url + still
    declare appropriate `acknowledge_cross_border_risk` in config.yaml if applicable.

Install:
    pip install openai

Auth:
    export OPENAI_API_KEY="sk-..."
"""
import os
from typing import Optional

from .base import LLMProvider, ProviderError


class OpenAIProvider(LLMProvider):
    """Adapter for GPT models via OpenAI API.

    Cross-border data transfer (when using default base_url) —
    see module docstring before use.
    """

    DEFAULT_MODEL = "gpt-4o"
    DATA_RESIDENCY = "US"
    CROSS_BORDER = True

    def __init__(self, model: str = None, **kwargs):
        super().__init__(model or self.DEFAULT_MODEL, **kwargs)
        api_key = kwargs.get("api_key") or os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise ProviderError(
                "OPENAI_API_KEY not set. Export it or pass api_key=... in config."
            )
        try:
            from openai import OpenAI
        except ImportError as e:
            raise ProviderError("openai package not installed: pip install openai") from e
        base_url = kwargs.get("base_url") or os.environ.get("OPENAI_BASE_URL")
        self.client = OpenAI(api_key=api_key, base_url=base_url) if base_url else OpenAI(api_key=api_key)

    def send(self, prompt: str, system: Optional[str] = None) -> str:
        try:
            messages = []
            if system:
                messages.append({"role": "system", "content": system})
            messages.append({"role": "user", "content": prompt})
            response = self.client.chat.completions.create(
                model=self.model,
                max_tokens=self.config.get("max_tokens", 4096),
                messages=messages,
                temperature=self.config.get("temperature", 0.1),
            )
            return response.choices[0].message.content
        except Exception as e:
            raise ProviderError(f"OpenAI API call failed: {e}") from e
