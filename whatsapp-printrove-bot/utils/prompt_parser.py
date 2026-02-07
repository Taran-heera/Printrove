import re

def normalize_prompt(user_text: str) -> str:
    """
    Minimal normalization. You can expand this to extract:
    - text quotes
    - style keywords
    - colors
    """
    t = user_text.strip()
    t = re.sub(r"\s+", " ", t)
    return t
