#!/usr/bin/env python3
"""Main entry point for GitAI."""

import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from gitai.cli.parser import create_parser
from gitai.cli.commands.split import SplitCommand


def main() -> int:
    """Main entry point."""
    commands = [SplitCommand()]
    parser = create_parser(commands)
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    for cmd in commands:
        if cmd.name == args.command:
            return cmd.execute(args)

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
