import json
from pathlib import Path
import re
from collections import defaultdict

from docling.chunking import HybridChunker
from docling_core.types.doc import DocItemLabel
from docling_core.transforms.chunker.doc_chunk import DocChunk

from src.config import CHUNK_CACHE_DIR
from .clean_parsed import normalize_docling_document


def get_chunks(document):
    # Check if chunks for the document already exist in the cache
    cache_path = get_chunk_cache_path(document)
    if cache_path.exists():
        return load_chunks(cache_path)
    # If not, normalize the document and create chunks, then save them to the cache
    document = normalize_docling_document(document)
    chunks = create_chunks([document])
    save_chunks(cache_path, chunks)
    return chunks

def get_chunk_cache_path(pdf_path: Path) -> Path:

    # filename = Path(document.origin.filename).stem
    file_path = Path(pdf_path)
    filename = file_path.stem

    return CHUNK_CACHE_DIR / f"{filename}.json"

def save_chunks(path: Path, chunks: list[DocChunk]):
    if path.exists():
        return
    
    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            [chunk.model_dump(mode="json") for chunk in chunks],
            f,
            indent=2,
            ensure_ascii=False,
        )


def load_chunks(path: Path) -> list[DocChunk]:

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [DocChunk.model_validate(chunk) for chunk in data]

def create_chunks(
    document,
    max_tokens: int = 512,
    merge_peers: bool = True,
):
    """
    Create HybridChunk objects from Docling documents.

    Args:
        documents: List of DoclingDocument objects.
        max_tokens: Maximum tokens per chunk.
        merge_peers: Merge neighbouring chunks when appropriate.

    Returns:
        List of HybridChunk objects.
    """

    chunker = HybridChunker(
        max_tokens=max_tokens,
        merge_peers=merge_peers,
    )
    return list(chunker.chunk(document))


SKIP_HEADINGS = {
    "Contents",
    "Table of Contents",
    "Foreword",
    "Preface",
    "Acknowledgements",
    "Acknowledgments",
    "Index",
}

def should_skip_chunk(chunk, heading_list, skip_headings):
    """
    Determine whether a chunk should be skipped before embedding.
    """

    # Skip unwanted headings
    if any(h in skip_headings for h in heading_list):
        return True

    # Skip empty chunks
    if not chunk.text.strip():
        return True

    # Collect all labels present in the chunk
    labels = {item.label for item in chunk.meta.doc_items}

    # Skip document indexes (Table of Contents)
    if DocItemLabel.DOCUMENT_INDEX in labels:
        return True

    return False


def process_chunks(
    chunks,
    skip_headings=SKIP_HEADINGS,
):
    """
    Process HybridChunks.

    This function only:
    - removes unwanted headings
    - adds heading hierarchy
    - extracts page number
    - Keeps the original HybridChunk for later processing

    It DOES NOT summarize images/tables.
    """
    processed_chunks = []

    for chunk in chunks:
        # -------------------------
        # Heading hierarchy
        # -------------------------
        heading_list = (
            [h.strip() for h in chunk.meta.headings]
            if chunk.meta.headings
            else []
        )
        if should_skip_chunk(chunk, heading_list, skip_headings):
            continue
        heading = " > ".join(heading_list)
        # -------------------------
        # Page number
        # -------------------------
        page = None
        if chunk.meta.doc_items:
            first_item = chunk.meta.doc_items[0]
            if first_item.prov:
                page = first_item.prov[0].page_no

        # -------------------------
        # Labels
        # -------------------------
        labels = sorted(
            {item.label.value for item in chunk.meta.doc_items}
        )
        # -------------------------
        # Store processed chunk
        # -------------------------
        processed_chunks.append(
            {
                # KEEP ORIGINAL CHUNK
                "chunk": chunk,
                # Metadata
                "metadata": {
                    "source": chunk.meta.origin.filename,
                    "heading": heading,
                    "page": page,
                    "labels": labels,
                },
            }
        )

    return processed_chunks

def is_heading_only(text):
    text = text.strip()

    lines = [l.strip() for l in text.splitlines() if l.strip()]

    # Very few lines
    if len(lines) <= 3:

        joined = " ".join(lines)

        # Contains almost no sentence punctuation
        if "." not in joined:

            # Looks like recommendation heading
            if re.search(r"Recommendation[s]?\s+\d", joined):
                return True

            # Very short
            if len(joined.split()) < 15:
                return True

    return False

def assign_chunk_indices(chunks):

    counters = defaultdict(int)

    for chunk in chunks:

        source = chunk["metadata"]["source"]

        chunk["metadata"]["doc_chunk_index"] = counters[source]

        counters[source] += 1