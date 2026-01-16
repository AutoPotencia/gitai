"""LLM providers."""

from .base import AbstractProvider
from .ollama import OllamaProvider
from .gemini import GeminiProvider

__all__ = [
    'AbstractProvider',
    'OllamaProvider',
    'GeminiProvider'
]

PROVIDERS = {
    "ollama": OllamaProvider,
    "gemini": GeminiProvider,
}

def create_provider(
    provider_name: str,
    model_name: str = None,
    **kwargs
) -> AbstractProvider:
    """
    Create a provider instance.

    Args:
        provider_name: Name of the provider (e.g., "ollama")
        model_name: Optional model name
        **kwargs: Additional provider-specific parameters

    Returns:
        Provider instance
    """
    if provider_name not in PROVIDERS:
        raise ValueError(f"Provider {provider_name} not found")
    provider_class = PROVIDERS[provider_name]
    return provider_class(model_name=model_name, **kwargs)