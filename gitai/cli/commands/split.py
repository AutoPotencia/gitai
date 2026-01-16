"""Split command implementation."""

import os
import argparse
from typing import Optional
from ..base import BaseCommand
from ...logger import Logger
from ...providers import create_provider
from ...use_cases import IngestChangesUseCase, GeneratePRsUseCase
from ...utils.diff import read_diff_from_file, parse_diff_into_hunks


class SplitCommand(BaseCommand):
    """Command for splitting changes into PRs."""

    name = "split"
    description = "Split changes into Pull Requests"

    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        """Add command-specific arguments."""
        parser.add_argument(
            '--diff-file', '-f',
            type=str,
            required=True,
            metavar='PATH',
            help='Path to diff file to analyze'
        )
        parser.add_argument(
            '--user-description', '-d',
            type=str,
            metavar='TEXT_OR_FILE',
            help='User description for PRs (text or file path)'
        )
        parser.add_argument(
            '--model', '-m',
            type=str,
            default='llama3.2:3b',
            metavar='MODEL',
            help='Ollama model to use (default: llama3.2:3b)'
        )
        parser.add_argument(
            '--provider', '-p',
            type=str,
            default='ollama',
            metavar='PROVIDER',
            help='Provider to use (default: ollama)'
        )

    def execute(self, args: argparse.Namespace) -> int:
        """Execute the split command."""
        # Initialize logger
        debug = args.verbose if hasattr(args, 'verbose') else False
        logger = Logger(debug=debug)

        logger.debug_log("Starting split command")
        logger.debug_log(f"Diff file: {args.diff_file}")
        logger.debug_log(f"User description: {args.user_description}")
        logger.debug_log(f"Model: {args.model}")

        # Read diff file
        logger.info(f"Reading diff from: {args.diff_file}")
        diff = read_diff_from_file(args.diff_file)
        if not diff:
            logger.error(f"Could not read diff file: {args.diff_file}")
            return 1

        logger.debug_log(f"Diff size: {len(diff)} chars")

        # Parse diff into hunks
        logger.info("Parsing diff into hunks...")
        hunks = parse_diff_into_hunks(diff)
        if not hunks:
            logger.error("No hunks found in diff")
            return 1

        logger.debug_log(f"Found {len(hunks)} hunks")
        logger.success(f"Parsed {len(hunks)} hunks from diff")

        # Read user description
        user_description = None
        if args.user_description:
            user_description = self._read_file_or_text(
                args.user_description, logger
            )

        # Initialize provider
        logger.info(f"Initializing {args.provider} provider...")
        try:
            provider = create_provider(args.provider, args.model)
            logger.debug_log(f"{args.provider} provider initialized")
        except ImportError as e:
            logger.error(f"Failed to initialize {args.provider}: {e}")
            return 1
        except Exception as e:
            logger.error(f"Error initializing {args.provider} provider: {e}")
            return 1

        # Ingest changes batch by batch
        logger.info("Ingesting changes batch by batch...")
        ingest_use_case = IngestChangesUseCase(
            provider, logger, batch_size=50
        )
        messages = ingest_use_case.execute(hunks, user_description)

        # Generate PRs using memory
        logger.info("Generating PRs from memory...")
        generate_use_case = GeneratePRsUseCase(provider, logger)
        prs = generate_use_case.execute(messages=messages)

        if not prs:
            logger.error("No PRs were generated")
            return 1

        logger.success(f"Generated {len(prs)} PRs")

        # Create PR directories
        base_dir = ".gitai"
        os.makedirs(base_dir, exist_ok=True)

        for pr in prs:
            pr_id = pr['id']
            pr_dir = os.path.join(base_dir, f"pr_{pr_id}")
            os.makedirs(pr_dir, exist_ok=True)

            # Save PR info
            info_file = os.path.join(pr_dir, "info.txt")
            with open(info_file, 'w', encoding='utf-8') as f:
                f.write(f"ID: {pr_id}\n")
                f.write(f"Name: {pr['name']}\n")
                f.write(f"Description: {pr['description']}\n")

            logger.info(f"Created PR directory: {pr_dir}")
            logger.debug_log(f"PR {pr_id}: {pr['name']}")

        logger.success("All PR directories created successfully")
        return 0

    def _read_file_or_text(
        self,
        input_str: str,
        logger: Logger
    ) -> Optional[str]:
        """Read content from file or return text directly."""
        if not input_str:
            return None

        if os.path.exists(input_str):
            try:
                with open(input_str, 'r', encoding='utf-8') as f:
                    content = f.read()
                logger.debug_log(
                    f"Read user description from file: {len(content)} chars"
                )
                return content
            except Exception as e:
                logger.error(f"Error reading file: {e}")
                return None
        else:
            logger.debug_log(
                f"Using user description as text: {len(input_str)} chars"
            )
            return input_str
