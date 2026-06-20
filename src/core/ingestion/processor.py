from .deduplication import remove_duplicate_pdfs
from src.config import PDF_DIR
from .parser import parse_pdfs
from .clean_parsed import extract_text, normalize_text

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

    print(f"Total PDFs      : {len(pdfs)}")
    print(f"Unique PDFs     : {len(unique_pdfs)}")
    print(f"Duplicate PDFs  : {len(duplicate_pdfs)}")
    
    if duplicate_pdfs:
        print(f"Found {len(duplicate_pdfs)} duplicate PDFs:")
        print("skipping duplicate files:")
    
    # unique pds are parsed into docling documents
    documents = parse_pdfs(unique_pdfs)

    for document in documents:
        text = extract_text(document)
        normalized_text = normalize_text(text)

        print("Original Text Preview:")
        print(text[:500])  # Print the first 500 characters of the original text
        print("--- End of Original Preview ---\n")

        print("\n--- Normalized Text Preview ---")
        print(normalized_text[:500])  # Print the first 500 characters of the normalized text
        print("--- End of Preview ---\n")

        break
        

        

