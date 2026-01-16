"""Diff parsing utility functions."""

import os
import re
from typing import Optional, List


def read_diff_from_file(file_path: str) -> Optional[str]:
    """Read diff from file."""
    try:
        expanded_path = os.path.expanduser(os.path.expandvars(file_path))

        if not os.path.exists(expanded_path):
            return None

        if not os.path.isfile(expanded_path):
            return None

        with open(expanded_path, 'r', encoding='utf-8') as f:
            diff_content = f.read()

        if not diff_content.strip():
            return None

        return diff_content

    except Exception:
        return None


def parse_diff_into_hunks(diff: str) -> List[str]:
    """
    Parse git diff into list of hunks.

    A hunk starts with @@ (hunk header) and continues until the next
    @@ or end of file. Each hunk includes its header.

    Args:
        diff: Git diff content

    Returns:
        List of hunk strings, each starting with @@
    """
    if not diff or not diff.strip():
        return []

    hunks = []
    current_hunk = None
    lines = diff.split('\n')

    for line in lines:
        # Check if line is a hunk header (starts with @@)
        if line.startswith('@@'):
            # Save previous hunk if exists
            if current_hunk is not None:
                hunks.append(current_hunk)
            # Start new hunk
            current_hunk = line + '\n'
        elif current_hunk is not None:
            # Continue current hunk
            current_hunk += line + '\n'
        # Lines before first hunk (file headers) are ignored

    # Add last hunk if exists
    if current_hunk is not None:
        hunks.append(current_hunk)

    return hunks
