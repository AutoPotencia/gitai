"""Logging utilities with colored output."""

import sys
import traceback
from typing import Optional


class Colors:
    """ANSI color codes."""
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    MAGENTA = '\033[0;35m'
    CYAN = '\033[0;36m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


class Logger:
    """Simple logger with colored output and debug mode."""

    def __init__(self, debug: bool = False):
        """
        Initialize logger.

        Args:
            debug: Enable debug logging
        """
        self.debug = debug

    def info(self, message: str) -> None:
        """Print info message in blue."""
        print(f"{Colors.BLUE}[INFO]{Colors.RESET} {message}")

    def success(self, message: str) -> None:
        """Print success message in green."""
        print(f"{Colors.GREEN}[SUCCESS]{Colors.RESET} {message}")

    def warning(self, message: str) -> None:
        """Print warning message in yellow."""
        print(f"{Colors.YELLOW}[WARNING]{Colors.RESET} {message}")

    def error(self, message: str) -> None:
        """Print error message in red."""
        
        traceback.print_exc()
        print(f"{Colors.RED}[ERROR]{Colors.RESET} {message}", file=sys.stderr)

    def debug_log(self, message: str) -> None:
        """Print debug message in cyan if debug mode is enabled."""
        if self.debug:
            print(f"{Colors.CYAN}[DEBUG]{Colors.RESET} {message}")
