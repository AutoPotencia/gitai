USER_PROMPT = """\
I will send you the diff changes in batches. \
Please analyze each batch and remember the changes. \
When I finish sending all batches, I will ask you \
how many logical and coherent Pull Requests you see \
in all the changes.
"""

def build_ingest_prompt(user_description: str = None) -> str:
    """
    Build system prompt for ingesting changes batch by batch.

    Args:
        user_description: Optional user description

    Returns:
        System prompt string
    """
    prompt = USER_PROMPT

    if user_description:
        prompt += f"\n\nUSER DESCRIPTION:\n{user_description}\n"

    return prompt
