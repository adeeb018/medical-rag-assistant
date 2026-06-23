from docling_core.types.doc import DocItemLabel


def enrich_chunks(processed_chunks):
    """
    Build the final embedding text for every processed chunk.
    """

    enriched_chunks = []

    for processed in processed_chunks:

        chunk = processed["chunk"]

        embedding_text = build_embedding_text(chunk)

        processed["embedding_text"] = embedding_text

        enriched_chunks.append(processed)

    return enriched_chunks


def build_embedding_text(chunk):

    parts = []
    for item in chunk.meta.doc_items:
        # -------------------------
        # Text
        # -------------------------
        if item.label == DocItemLabel.TEXT:
            parts.append(extract_text(item))
        # -------------------------
        # Table
        # -------------------------
        elif item.label == DocItemLabel.TABLE:
            parts.append(extract_table(item))
        # -------------------------
        # Picture
        # -------------------------
        elif item.label == DocItemLabel.PICTURE:
            parts.append(extract_picture(item))
        # -------------------------
        # Caption
        # -------------------------
        elif item.label == DocItemLabel.CAPTION:
            parts.append(extract_caption(item))

    return "\n\n".join(
        part.strip()
        for part in parts
        if part.strip()
    )

def extract_text(item):
    """
    Placeholder.

    We'll replace this after inspecting DocItem.
    """

    return "[TEXT]"

def extract_table(item):
    """
    Placeholder.

    Later this will:
        Table -> Markdown -> GPT Summary
    """

    return "[TABLE SUMMARY]"

def extract_picture(item):
    """
    Placeholder.

    Later this will call GPT-4.1 Vision.
    """

    return "[IMAGE SUMMARY]"

def extract_caption(item):

    return "[CAPTION]"