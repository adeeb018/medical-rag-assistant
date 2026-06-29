from pathlib import Path

from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption,
    InputFormat,
)
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling_core.types.doc.document import DoclingDocument

from src.config import PARSED_DIR

# Configure once
pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = False
# pipeline_options.generate_picture_images = False

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(
            pipeline_options=pipeline_options
        )
    }
)



def parse_pdf(pdf_path: Path) -> DoclingDocument:

    """
    Load a parsed DoclingDocument if it exists.
    Otherwise parse the PDF and return the document.
    This function does NOT save the document.
    """

    PARSED_DIR.mkdir(parents=True, exist_ok=True)
    json_path = PARSED_DIR / f"{pdf_path.stem}.json"
    if json_path.exists():
        print(f"✓ Loading parsed document: {pdf_path.name}")
        return DoclingDocument.load_from_json(json_path), True
    print(f"→ Parsing: {pdf_path.name}")
    result = converter.convert(pdf_path)

    return result.document, False


def save_document(document: DoclingDocument):

    """
    Save a DoclingDocument as JSON.
    The existing file is overwritten so the saved document
    always reflects the latest normalized version.
    """

    PARSED_DIR.mkdir(parents=True, exist_ok=True)
    json_path = PARSED_DIR / f"{Path(document.origin.filename).stem}.json"
    document.save_as_json(json_path)

    print(f"✓ Saved parsed document: {document.origin.filename}")


def load_document(pdf_path: Path) -> DoclingDocument:

    """
    Load a previously saved DoclingDocument.
    Args:
        pdf_path: Original PDF path.
    Returns:
        DoclingDocument
    """
    json_path = PARSED_DIR / f"{pdf_path.stem}.json"
    if not json_path.exists():
        raise FileNotFoundError(
            f"Parsed document not found: {json_path}"
        )
    
    return DoclingDocument.load_from_json(json_path)