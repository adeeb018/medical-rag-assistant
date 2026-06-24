from pathlib import Path
from hashlib import sha256
import hashlib
from typing import List, Tuple


def get_file_hash(file_path: Path, chunk_size: int = 8192) -> str:
    """
    Computes the SHA-256 hash of a file.
    Args:
        file_path: Path to the file.
        chunk_size: Number of bytes to read at a time.
    Returns:
        Hexadecimal SHA-256 hash.
    """

    hasher = sha256()

    with file_path.open("rb") as f:
        while chunk := f.read(chunk_size):
            hasher.update(chunk)
    return hasher.hexdigest()

def remove_duplicate_pdfs(pdf_files: List[Path]) -> Tuple[List[Path], List[Path]]:
    """
    Removes duplicate PDFs based on SHA-256 hash.
    Args:
        pdf_files: List of PDF file paths.
    Returns:
        Tuple containing:
            - unique_pdfs
            - duplicate_pdfs
    """

    seen_hashes = set()
    unique_pdfs = []
    duplicate_pdfs = []

    for pdf in pdf_files:
        file_hash = get_file_hash(pdf)

        if file_hash in seen_hashes:
            duplicate_pdfs.append(pdf)
        else:
            seen_hashes.add(file_hash)
            unique_pdfs.append(pdf)

    return unique_pdfs, duplicate_pdfs


def deduplicate_chunks(enriched_chunks):
    seen = set()
    unique_chunks = []

    for chunk in enriched_chunks:

        h = chunk_hash(chunk["text"])

        if h in seen:
            continue

        seen.add(h)
        unique_chunks.append(chunk)
    return unique_chunks

def chunk_hash(text):
    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()