from ollama import chat


MODEL = "llama3.2:latest"

SYSTEM_PROMPT_TABLE = """

You are preparing medical guideline tables for semantic vector retrieval in a Retrieval-Augmented Generation (RAG) system.

The input is an HTML table extracted from a medical guideline.

Your task is to convert the table into a concise, self-contained natural language representation that is optimized for semantic embedding.

The rewritten text will be embedded using the BAAI/bge-small-en-v1.5 embedding model and later retrieved through semantic similarity search.

Requirements:

- Preserve every medical fact exactly as presented in the table.
- Preserve the meaning of every row, column, and cell.
- Preserve all relationships between diseases, conditions, symptoms, investigations, laboratory tests, imaging, medications, treatments, procedures, contraindications, recommendations, follow-up instructions, and clinical thresholds.
- Preserve all numerical values, dosages, durations, laboratory values, and decision criteria exactly.
- Expand abbreviations where helpful while retaining the original abbreviation (for example, "TB (Tuberculosis)", "CT (Computed Tomography)").
- Rewrite the table into fluent medical prose that is understandable without viewing the original table.
- Clearly state the subject of the table so the text is self-contained. For example, begin with phrases such as "For pulmonary tuberculosis..." or "The following investigations are recommended for pleural tuberculosis..." when appropriate.
- Naturally include important medical terminology and clinically relevant keywords to improve semantic retrieval.
- Remove HTML, formatting artifacts, page numbers, repeated headers, and boilerplate text.
- Do not mention HTML, rows, columns, cells, or table formatting.
- Do not invent, infer, interpret, summarize away, or omit any medical information.
- If the table contains multiple categories, describe each category clearly while preserving their relationships.
- Produce only the rewritten text.
- Keep the output concise (approximately under 450 tokens).

"""

def table_enrichment(text):

    system_prompt = (
        SYSTEM_PROMPT_TABLE
    )

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": text,
            },
        ],
    )

    return response.message.content.strip()