from .bm25_index import build_bm25_index

from .embedding import create_embeddings

from .enricher import build_chunk_text, build_document_index

from .chunker import assign_chunk_indices, create_chunks, get_chunk_cache_path, load_chunks, process_chunks, save_chunks

from .deduplication import deduplicate_chunks, remove_duplicate_pdfs
from src.config import PDF_DIR
from .parser import load_document, parse_pdf, save_document
from .clean_parsed import normalize_docling_document
from transformers import AutoTokenizer
from src.utils.logger import setup_logging

setup_logging()
import logging

logger = logging.getLogger(__name__)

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
        logger.warning("Found %d duplicate PDFs.", len(duplicate_pdfs))
        logger.warning("Skipping duplicate files.")
    
    # unique pds are parsed into docling documents
    # documents = parse_pdfs(unique_pdfs)
    all_processed_chunks = []
    documents = {}

    total_pdf = len(unique_pdfs)

    for index, pdf_path in enumerate(unique_pdfs, start=1):
        logger.info("Processing PDF %d/%d: %s",index,total_pdf,pdf_path.name,)
        cache_path = get_chunk_cache_path(pdf_path)

        if cache_path.exists():
            chunks = load_chunks(cache_path)
            document = load_document(pdf_path)
        else:
            # parse_pdf saves the document in parsed folder as json
            document, from_cache = parse_pdf(pdf_path)
            if not from_cache:
                document = normalize_docling_document(document)
                save_document(document)
    
            chunks = create_chunks(document)
            save_chunks(cache_path, chunks)
        
        documents[document.origin.filename] = build_document_index(document)

        processed_chunks = process_chunks(chunks)
        all_processed_chunks.extend(processed_chunks)

    enriched_chunks = build_chunk_text(all_processed_chunks,documents)

    unique_chunks = deduplicate_chunks(enriched_chunks)

    assign_chunk_indices(unique_chunks)

    build_bm25_index(chunks=unique_chunks,)

    create_embeddings(chunks=unique_chunks)