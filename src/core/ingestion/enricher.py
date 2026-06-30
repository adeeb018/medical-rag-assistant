from .table_enricher import table_enrichment
import time
import logging

logger = logging.getLogger(__name__)

i = 0
total_documents = 61
current_document = None
document_count = 0
def build_chunk_text(processed_chunks, documents):
    global current_document,document_count,total_documents

    enriched_chunks = []

    for processed in processed_chunks:

        chunk = processed["chunk"]

        filename = processed["metadata"]["source"]
        heading = processed["metadata"]["heading"]

        if filename != current_document:
            current_document = filename
            document_count += 1
            logger.info("Processing document %d/%d: %s",document_count,
                        total_documents,filename,)
            time.sleep(1)
        document_index = documents[filename]

        text = create_chunk_text(chunk,document_index)

        if heading:
            text = heading + "\n\n" + text

        processed["text"] = text

        enriched_chunks.append(processed)

    return enriched_chunks

def create_chunk_text(chunk, document_index):
    global i
    """
    Reconstruct a chunk in its original reading order.

    - Text is copied directly.
    - Tables are converted to markdown (later summarized).

    Returns:
        str: Enriched text for embedding.
    """

    parts = []

    document = document_index["document"]

    for item in chunk.meta.doc_items:

        label = item.label.value
        # -------------------------
        # Text
        # -------------------------
        # if label == "text":
        if label in {"text", "list_item", "section_header"}:

            text_item = get_text(document_index, item.self_ref)

            if text_item and text_item.text:
                text = text_item.text.strip()
                if text:
                    parts.append(text)

        # -------------------------
        # Table
        # -------------------------
        elif label == "table":
            
            table = get_table(document_index, item.self_ref)

            if table:
                html = table.export_to_html(document)

                summary = enrich_table(html)

                if summary:
                    i=i+1
                    logger.debug("Added table summary #%d", i)
                    parts.append(f"Table Summary:\n{summary}")

    return "\n\n".join(parts)


def get_text(document_index, self_ref):
    return document_index["texts"].get(self_ref)


def get_table(document_index, self_ref):
    return document_index["tables"].get(self_ref)

def enrich_table(table_html: str) -> str:
    """
    Convert an HTML table into an embedding-friendly representation.

    The returned text should:
    1. Summarize the table's purpose and key information in natural language.
    2. Preserve the original table structure for exact value retrieval.

    This function is intended to be backed by an LLM. During development,
    it returns the original HTML unchanged.

    Args:
        table_html: HTML exported from a Docling TableItem.

    Returns:
        A formatted string containing the generated summary together with the
        original table content.
    """
    table_str = table_enrichment(table_html)
    return table_str

def build_document_index(document):
    """
    Create fast lookup dictionaries for a DoclingDocument.
    """

    return {
        "document": document,

        "texts": {
            item.self_ref: item
            for item in document.texts
        },

        "tables": {
            item.self_ref: item
            for item in document.tables
        },
    }