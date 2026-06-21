from docling.chunking import HybridChunker


def create_chunks(
    documents,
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

    chunks = []

    for document in documents:
        chunks.extend(chunker.chunk(document))

    return chunks


SKIP_HEADINGS = {
    "Contents",
    "Table of Contents",
    "Foreword",
    "Preface",
    "Acknowledgements",
    "Acknowledgments",
    "Index",
}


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

        if any(h in skip_headings for h in heading_list):
            continue

        heading = " > ".join(heading_list)

        # -------------------------
        # Text
        # -------------------------
        text = chunk.text.strip()

        if heading and not text.startswith(heading):
            text = f"{heading}\n\n{text}"

        # -------------------------
        # Page number
        # -------------------------
        page = None

        if chunk.meta.doc_items:
            first_item = chunk.meta.doc_items[0]

            if first_item.prov:
                page = first_item.prov[0].page_no

        processed_chunks.append(
            {
                # KEEP ORIGINAL CHUNK
                "chunk": chunk,

                # Text that will later be enriched
                "text": text,

                # Metadata
                "metadata": {
                    "source": chunk.meta.origin.filename,
                    "heading": heading,
                    "page": page,
                },
            }
        )

    return processed_chunks