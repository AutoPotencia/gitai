"""CLI parser."""

import argparse
from typing import List
from .commands.split import SplitCommand
from .base import BaseCommand


def create_parser(commands: List[BaseCommand]) -> argparse.ArgumentParser:
    """Create argument parser with commands."""
    parser = argparse.ArgumentParser(
        description='GitAI - Intelligent PR organization tool'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable debug logging'
    )

    subparsers = parser.add_subparsers(
        dest='command',
        help='Command to execute'
    )

    for cmd in commands:
        subparser = subparsers.add_parser(
            cmd.name,
            help=cmd.description
        )
        subparser.add_argument(
            '-v', '--verbose',
            action='store_true',
            help='Enable debug logging'
        )
        cmd.add_arguments(subparser)

    return parser
