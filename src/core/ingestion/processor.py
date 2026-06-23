from pathlib import Path

from .enricher import enrich_chunks

from .chunker import create_chunks, get_chunk_cache_path, load_chunks, process_chunks, save_chunks

from .deduplication import remove_duplicate_pdfs
from src.config import PDF_DIR
from .parser import parse_pdf
from .clean_parsed import normalize_docling_document
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
# tokenizer = AutoTokenizer.from_pretrained("BAAI/bge-base-en-v1.5")
def discover_pdfs():
    """
    Discover all PDF files in the PDF_DIR.
    Returns:
        List of Path objects for each PDF file.
    """
    return list(PDF_DIR.rglob("*.pdf"))

if __name__ == "__main__":

    pdfs = discover_pdfs()

    unique_pdfs, duplicate_pdfs = remove_duplicate_pdfs(pdfs)
    
    if duplicate_pdfs:
        print(f"Found {len(duplicate_pdfs)} duplicate PDFs:")
        print("skipping duplicate files:")
    
    # unique pds are parsed into docling documents
    # documents = parse_pdfs(unique_pdfs)
    all_processed_chunks = []

    for pdf_path in unique_pdfs:
        cache_path = get_chunk_cache_path(pdf_path)

        if cache_path.exists():
            chunks = load_chunks(cache_path)
        else:
            document = parse_pdf(pdf_path)
            document = normalize_docling_document(document)
            chunks = create_chunks(document)
            save_chunks(cache_path, chunks)

        processed_chunks = process_chunks(chunks)
        all_processed_chunks.extend(processed_chunks)

    
    

    


