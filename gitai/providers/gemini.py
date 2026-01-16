"""Gemini provider implementation using Google Generative AI."""

import os
from typing import Optional, Any
from .base import AbstractProvider

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    HAS_GOOGLE_GENAI = True
except ImportError:
    HAS_GOOGLE_GENAI = False
    ChatGoogleGenerativeAI = None


class GeminiProvider(AbstractProvider):
    """Gemini provider using Google Generative AI."""

    provider_name = "gemini"

    def __init__(
        self,
        model_name: Optional[str] = None,
        api_key: Optional[str] = None,
        **kwargs
    ):
        """
        Initialize Gemini provider.

        Args:
            model_name: Model name to use (default: gemini-pro)
            api_key: Google API key (defaults to GOOGLE_API_KEY env var)
            **kwargs: Additional provider-specific parameters
        """
        if not HAS_GOOGLE_GENAI:
            raise ImportError(
                "Gemini provider requires langchain-google-genai. "
                "Install with: pip install langchain-google-genai"
            )
        if model_name is None:
            model_name = "models/gemini-2.5-flash-lite"
        if api_key is None:
            api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
            if not api_key:
                raise ValueError(
                    "Google Gemini API key is required. Set GOOGLE_GEMINI_API_KEY "
                    "environment variable or pass api_key parameter."
                )
        super().__init__(model_name, api_key, **kwargs)
        self._client = None

    def get_client(self) -> Any:
        """Get Gemini client instance."""
        if self._client is None:
            self._client = ChatGoogleGenerativeAI(
                model=self.model_name,
                google_api_key=self.api_key,
                temperature=0
            )
        return self._client

    def invoke(self, prompt, parser=None, **kwargs):
        """
        Invoke Gemini with a prompt or messages.

        Args:
            prompt: Prompt string or list of messages
            parser: Optional parser to chain
            **kwargs: Additional parameters

        Returns:
            Response from the model
        """
        client = self.get_client()

        if parser is not None:
            chain = client | parser
            response = chain.invoke(prompt)
        else:
            response = client.invoke(prompt)

        if hasattr(response, 'content'):
            return response.content
        return response