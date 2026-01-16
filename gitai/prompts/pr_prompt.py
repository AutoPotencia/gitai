"""Prompt builder for PR generation."""

USER_DESCRIPTION_PROMPT = """\
Now that you have seen all the changes, analyze all the hunks \
I sent you and determine how many logical and coherent pull requests \
I should be created.

For each PR, provide:
- A unique ID (pr1, pr2, pr3, ...)
- A descriptive name
- A brief description of what the PR does

"""



def build_pr_question_prompt(
    format_instructions: str = None
) -> str:
    """
    Build prompt for PR question.

    Args:
        format_instructions: Optional format instructions from parser

    Returns:
        Prompt string
    """

    prompt = USER_DESCRIPTION_PROMPT

    if format_instructions:
        prompt += f"\n\n{format_instructions}\n"

    return prompt
