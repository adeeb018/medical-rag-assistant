import re


def tokenize(text: str) -> list[str]:
    """
    Tokenizer used by BM25.
    """

    return re.findall(
        r"\b\w+\b",
        text.lower(),
    )