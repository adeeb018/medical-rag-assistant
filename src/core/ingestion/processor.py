from .chunker import create_chunks, process_chunks

from .deduplication import remove_duplicate_pdfs
from src.config import PDF_DIR
from .parser import parse_pdfs
from .clean_parsed import normalize_docling_document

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

    # print(f"Total PDFs      : {len(pdfs)}")
    # print(f"Unique PDFs     : {len(unique_pdfs)}")
    # print(f"Duplicate PDFs  : {len(duplicate_pdfs)}")
    
    if duplicate_pdfs:
        print(f"Found {len(duplicate_pdfs)} duplicate PDFs:")
        print("skipping duplicate files:")
    
    # unique pds are parsed into docling documents
    documents = parse_pdfs(unique_pdfs)
    # i=0
    # normalize the text items in the docling documents
    for document in documents:
        document = normalize_docling_document(document)

    # create chunks from the docling documents
    all_chunks = create_chunks(documents)
    # text-data is processed to remove unwanted headings, add heading hierarchy
    processed_chunks = process_chunks(all_chunks)
    


        

        

