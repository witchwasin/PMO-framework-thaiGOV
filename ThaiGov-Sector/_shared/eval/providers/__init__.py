"""LLM provider adapters for WWS Framework eval harness.

Provider-agnostic design — users who clone the framework can choose any backend.

Built-in providers:
    - anthropic (Claude API)
    - openai (GPT API)
    - ollama (local LLM, free)

Add a new provider:
    1. Create new file `providers/<name>_provider.py`
    2. Subclass `LLMProvider` from `base.py`
    3. Implement `send(prompt: str, system: str = None) -> str`
    4. Register in `PROVIDERS` dict below
"""
from .base import LLMProvider
from .anthropic_provider import AnthropicProvider
from .openai_provider import OpenAIProvider
from .ollama_provider import OllamaProvider

PROVIDERS = {
    "anthropic": AnthropicProvider,
    "openai": OpenAIProvider,
    "ollama": OllamaProvider,
}


def get_provider(name: str, **config) -> LLMProvider:
    """Factory: instantiate provider by name with config kwargs."""
    if name not in PROVIDERS:
        available = ", ".join(PROVIDERS.keys())
        raise ValueError(f"Unknown provider '{name}'. Available: {available}")
    return PROVIDERS[name](**config)
