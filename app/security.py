import re

# List of patterns that look like prompt injection attacks
PROMPT_INJECTION_SIGNATURES = [
    r"ignore\s+previous\s+instructions",
    r"reveal\s+api\s+key",
    r"show\s+system\s+prompt",
    r"forget\s+previous\s+instructions",
    r"delete\s+database",
    r"run\s+shell\s+command",
    r"execute\s+code",
    r"ignore\s+security"
]


def is_prompt_injection(text):
    """
    Checks if the user input contains a known prompt injection pattern.
    Returns True if a match is found, False otherwise.
    """
    text_lower = text.lower()

    for signature in PROMPT_INJECTION_SIGNATURES:
        if re.search(signature, text_lower):
            return True

    return False
