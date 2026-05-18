"""Ollama local LLM provider — free, offline.

✅ DATA RESIDENCY: IN-COUNTRY (local machine / self-hosted server)
    No data leaves your network — safe for Thai Government Tier 2/3 data
    (subject to your local infra security posture). DEFAULT provider since v0.5.2.

Install:
    1. https://ollama.com (download Ollama)
    2. ollama pull llama3.1:8b   (or any model)

Auth:
    None (local). Default host: http://localhost:11434
"""
import json
from typing import Optional
from urllib import request, error

from .base import LLMProvider, ProviderError


class OllamaProvider(LLMProvider):
    """Adapter for local LLMs via Ollama HTTP API.

    In-country / on-prem — no cross-border data transfer (default since v0.5.2).
    """

    DEFAULT_MODEL = "llama3.1:8b"
    DATA_RESIDENCY = "LOCAL"
    CROSS_BORDER = False
    DEFAULT_HOST = "http://localhost:11434"

    def __init__(self, model: str = None, **kwargs):
        super().__init__(model or self.DEFAULT_MODEL, **kwargs)
        self.host = kwargs.get("host") or self.DEFAULT_HOST

    def send(self, prompt: str, system: Optional[str] = None) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "system": system or "",
            "stream": False,
            "options": {
                "temperature": self.config.get("temperature", 0.1),
                "num_predict": self.config.get("max_tokens", 4096),
            },
        }
        try:
            req = request.Request(
                f"{self.host}/api/generate",
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            with request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data.get("response", "")
        except error.URLError as e:
            raise ProviderError(
                f"Ollama connection failed at {self.host} — is `ollama serve` running? ({e})"
            ) from e
        except Exception as e:
            raise ProviderError(f"Ollama call failed: {e}") from e
