import re
import unicodedata
from docling_core.types.doc import DoclingDocument


def normalize_text(text: str) -> str:
    """
    Normalize text without changing its meaning.
    Safe for medical documents.
    """
    if not text:
        return text

    # Normalize Unicode (ﬁ -> fi, etc.)
    text = unicodedata.normalize("NFKC", text)
    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Remove zero-width characters
    text = re.sub(r"[\u200B-\u200D\uFEFF]", "", text)
    # Replace non-breaking spaces
    text = text.replace("\u00A0", " ")
    # Normalize quotes
    text = (
        text.replace("“", '"')
            .replace("”", '"')
            .replace("‘", "'")
            .replace("’", "'")
    )
    # Normalize dashes
    text = (
        text.replace("–", "-")
            .replace("—", "-")
    )
    # Remove trailing spaces
    text = re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)
    # Collapse multiple spaces
    text = re.sub(r"[ ]{2,}", " ", text)
    # Collapse excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()

def normalize_docling_document(document: DoclingDocument) -> DoclingDocument:
    """
    Normalize text items in-place inside a DoclingDocument.
    Only TextItem objects are modified.
    Tables, pictures, metadata and provenance remain unchanged.
    Returns:
        The same DoclingDocument instance for convenience.
    """

    for item in document.texts:
        item.text = normalize_text(item.text)

    return document