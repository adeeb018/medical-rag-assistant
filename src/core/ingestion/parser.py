from pathlib import Path

from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption,
    InputFormat,
)
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling_core.types.doc import DoclingDocument

from src.config import PARSED_DIR


def parse_pdfs(pdf_paths: list[Path]) -> list[DoclingDocument]:
    """
    Convert PDFs into DoclingDocuments.

    - Uses cached JSON if available.
    - Otherwise parses the PDF and saves the parsed document.
    - OCR is disabled because the PDFs are born-digital (WHO/NICE/PubMed).
    """

    # Create parsed directory if it doesn't exist
    PARSED_DIR.mkdir(parents=True, exist_ok=True)

    # Configure PDF pipeline
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = False

    converter = DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(
                pipeline_options=pipeline_options
            )
        }
    )

    documents = []
    total = len(pdf_paths)

    for index, pdf_path in enumerate(pdf_paths, start=1):

        json_path = PARSED_DIR / f"{pdf_path.stem}.json"

        print(f"[{index}/{total}] {pdf_path.name}")

        try:
            # Load cached document
            if json_path.exists():
                print("   ✓ Loading cached document")
                document = DoclingDocument.load_from_json(json_path)

            # Parse and cache
            else:
                print("   → Parsing PDF")

                result = converter.convert(pdf_path)
                document = result.document

                print("   → Saving parsed document")
                document.save_as_json(json_path)

            documents.append(document)

        except Exception as e:
            print(f"   ❌ Failed to process {pdf_path.name}")
            print(f"      {e}")

    print(f"\nSuccessfully loaded {len(documents)} documents.")

    return documents