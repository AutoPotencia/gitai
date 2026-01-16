"""Base command class."""

import argparse
from abc import ABC, abstractmethod


class BaseCommand(ABC):
    """Base class for CLI commands."""

    name: str
    description: str

    @abstractmethod
    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        """Add command-specific arguments."""
        pass

    @abstractmethod
    def execute(self, args: argparse.Namespace) -> int:
        """Execute the command."""
        pass
