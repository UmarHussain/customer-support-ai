import re


def normalize_text(text: str) -> str:
    """Keep apostrophes and decimal separators between digits."""
    text = text.lower().replace("’", "'")
    text = re.sub(r"""[!?;:"“”()\[\]/_–—-]""", " ", text)
    # Replace a dot or comma if either neighbor is not a digit.
    text = re.sub(r"(?<!\d)[.,]|[.,](?!\d)", " ", text)
    return " ".join(text.split())
