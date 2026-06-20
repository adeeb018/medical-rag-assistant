import re
import unicodedata
from docling_core.types.doc import DoclingDocument

def extract_text(document: DoclingDocument) -> str:
    """
    Extract text from a DoclingDocument.

    Markdown preserves document structure (headings, lists, tables)
    and generally gives better RAG chunks than plain text.
    """
    return document.export_to_markdown()


def normalize_text(text: str) -> str:
    """
    Safely normalize extracted text without removing
    any medical information.
    """
    # Normalize Unicode (ﬁ → fi, etc.)
    text = unicodedata.normalize("NFKC", text)
    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Remove zero-width characters
    text = re.sub(r"[\u200B-\u200D\uFEFF]", "", text)
    # Replace non-breaking spaces
    text = text.replace("\u00A0", " ")
    # Normalize quotation marks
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