"""Use case for ingesting changes batch by batch with memory."""

from typing import List, Optional
from langchain_core.messages import (
    SystemMessage, HumanMessage, AIMessage, BaseMessage
)
from ..providers import AbstractProvider
from ..prompts import build_ingest_prompt, SYSTEM_PROMPT
from ..logger import Logger


class IngestChangesUseCase:
    """Use case for ingesting changes batch by batch with memory."""

    def __init__(
        self,
        provider: AbstractProvider,
        logger: Logger,
        batch_size: int = 5
    ):
        """
        Initialize use case.

        Args:
            provider: LLM provider instance
            logger: Logger instance
            batch_size: Number of hunks per batch
        """
        self.provider = provider
        self.logger = logger
        self.batch_size = batch_size

    def execute(
        self,
        hunks: List[str],
        user_description: Optional[str] = None
    ) -> List[BaseMessage]:
        """
        Ingest changes batch by batch and create memory.

        Args:
            hunks: List of diff hunks
            user_description: Optional user description

        Returns:
            List of messages (memory) with conversation history
        """
        self.logger.debug_log(
            f"Starting ingesta de cambios: {len(hunks)} hunks"
        )

        # Initialize conversation with system prompt
        user_prompt = build_ingest_prompt(user_description)
        full_system_prompt = f"{SYSTEM_PROMPT}\n\n{user_prompt}"
        messages = [SystemMessage(content=full_system_prompt)]

        # Send hunks batch by batch
        total_batches = (len(hunks) + self.batch_size - 1) // \
            self.batch_size

        for batch_idx in range(total_batches):
            start_idx = batch_idx * self.batch_size
            end_idx = min(start_idx + self.batch_size, len(hunks))
            batch = hunks[start_idx:end_idx]

            self.logger.debug_log(
                f"Enviando batch {batch_idx + 1}/{total_batches} "
                f"({len(batch)} hunks)"
            )

            # Build batch prompt
            batch_prompt = self._build_batch_prompt(
                batch, batch_idx + 1, total_batches
            )

            # Send batch to model
            messages.append(HumanMessage(content=batch_prompt))

        self.logger.debug_log(
            f"Ingesta completada. Memoria con {len(messages)} mensajes"
        )
        return messages

    def _build_batch_prompt(
        self,
        batch: List[str],
        batch_num: int,
        total_batches: int
    ) -> str:
        """
        Build prompt for a batch of hunks.

        Args:
            batch: List of hunk strings
            batch_num: Current batch number (1-indexed)
            total_batches: Total number of batches

        Returns:
            Formatted batch prompt
        """
        # Join hunks and escape curly braces in diff content
        batch_content = "\n".join(batch)
        escaped_content = batch_content.replace("{", "{{").replace("}", "}}")

        prompt = (
            f"I'm going to send you the changes from batch {batch_num}/"
            f"{total_batches}:\n\n"
            f"```diff\n{escaped_content}\n```\n\n"
        )

        if batch_num < total_batches:
            prompt += (
                "Remember these changes. I will send you more changes after."
            )
        else:
            prompt += (
                "These are all the changes. When I finish sending you all "
                "of them, I will ask you how many PRs you see."
            )

        return prompt