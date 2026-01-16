"""Use case for generating PRs from diff."""

from typing import List, Dict, Optional
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.messages import (
    SystemMessage, HumanMessage, BaseMessage
)
from ..providers import AbstractProvider
from ..prompts import build_pr_question_prompt, SYSTEM_PROMPT
from ..logger import Logger
from pydantic import BaseModel, Field

class PR(BaseModel):
    """Model for a single Pull Request."""

    id: str = Field(
        description="Unique identifier for the PR (e.g., pr1, pr2, pr3)"
    )
    name: str = Field(
        description="Descriptive name for the PR"
    )
    description: str = Field(
        description="Brief description of what the PR does"
    )


class PRList(BaseModel):
    """Model for list of Pull Requests."""

    prs: List[PR] = Field(
        description="List of logical and coherent Pull Requests"
    )


class GeneratePRsUseCase:
    """Use case for generating PRs from diff using LLM."""

    def __init__(self, provider: AbstractProvider, logger: Logger):
        """
        Initialize use case.

        Args:
            provider: LLM provider instance
            logger: Logger instance
        """
        self.provider = provider
        self.logger = logger

    def execute(
        self,
        diff: Optional[str] = None,
        messages: Optional[List[BaseMessage]] = None,
        user_description: Optional[str] = None
    ) -> List[Dict[str, any]]:
        """
        Generate list of PRs from diff or existing conversation memory.

        Args:
            diff: Git diff content (if not using memory)
            messages: List of messages from previous conversation
            user_description: Optional user description

        Returns:
            List of PR dictionaries with id, name, description
        """
        parser = PydanticOutputParser(pydantic_object=PRList)
        format_instructions = parser.get_format_instructions()

        if messages is not None:
            self.logger.debug_log("Generating PRs from memory...")
            pr_question = build_pr_question_prompt(format_instructions)

            messages_with_question = messages + [
                HumanMessage(content=pr_question)
            ]
            final_messages = messages_with_question
        else:
            raise ValueError(
                "Either diff or messages must be provided. "
                "Direct diff processing is not supported in this version."
            )

        try:
            response: PRList = self.provider.invoke(final_messages, parser)
            self.logger.debug_log("LLM response parsed successfully")

            prs = [
                {
                    'id': pr.id,
                    'name': pr.name,
                    'description': pr.description
                }
                for pr in response.prs
            ]

            self.logger.debug_log(f"Extracted {len(prs)} PRs")
            return prs

        except Exception as e:
            self.logger.error(f"Failed to parse response: {e}")
            self.logger.debug_log(f"Error type: {type(e).__name__}")
            return []
