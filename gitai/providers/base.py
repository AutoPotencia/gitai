"""Abstract base class for LLM providers."""

from abc import ABC, abstractmethod
from typing import Optional, Any


class AbstractProvider(ABC):
    """Abstract base class for LLM providers."""

    def __init__(self, model_name: Optional[str] = None,
                 api_key: Optional[str] = None, **kwargs):
        """
        Initialize provider.

        Args:
            model_name: Model name to use
            api_key: API key for authentication
            **kwargs: Additional provider-specific parameters
        """
        self.model_name = model_name
        self.api_key = api_key

    @abstractmethod
    def get_client(self) -> Any:
        """
        Get the LLM client instance.

        Returns:
            LLM client instance
        """
        pass

    @abstractmethod
    def invoke(self, prompt: str, **kwargs) -> str:
        """
        Invoke the LLM with a prompt.

        Args:
            prompt: Prompt text
            **kwargs: Additional parameters

        Returns:
            LLM response text
        """
        pass
