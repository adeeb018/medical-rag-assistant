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

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(
            pipeline_options=pipeline_options
        )
    }
)


def parse_pdf(pdf_path: Path) -> DoclingDocument:
    """
    Convert a single PDF into a DoclingDocument.
    - Uses cached JSON if available.
    - Otherwise parses the PDF and caches it.
    """

    PARSED_DIR.mkdir(parents=True, exist_ok=True)

    json_path = PARSED_DIR / f"{pdf_path.stem}.json"

    if json_path.exists():
        print(f"✓ Loading parsed document: {pdf_path.name}")
        return DoclingDocument.load_from_json(json_path)

    print(f"→ Parsing: {pdf_path.name}")

    result = converter.convert(pdf_path)
    document = result.document

    document.save_as_json(json_path)

    print(f"✓ Saved parsed document: {pdf_path.name}")

    return document