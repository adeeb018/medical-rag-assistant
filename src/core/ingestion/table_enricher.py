from ollama import Client
import httpx

from src.config import LLM_MODEL
from .table_cache import load_cached_summary, save_cached_summary
import logging

logger = logging.getLogger(__name__)

client = Client(
    timeout=httpx.Timeout(180.0)
)

SYSTEM_PROMPT_TABLE = """

You are converting medical guideline tables into searchable text for a Retrieval-Augmented Generation (RAG) system.

Your input is a single HTML table extracted from a medical guideline.

Your task is to rewrite the table as self-contained natural language while preserving every piece of medical information.

Requirements

1. Preserve every medical fact exactly as presented.
2. Do not add, remove, infer, interpret, summarize, or modify any medical information.
3. Preserve all relationships between diseases, symptoms, investigations, imaging, laboratory tests, medications, procedures, contraindications, recommendations, follow-up instructions, thresholds, and decision criteria.
4. Preserve all numerical values exactly, including dosages, durations, percentages, laboratory values, age ranges, frequencies, and clinical thresholds.
5. Expand abbreviations when appropriate while retaining the original abbreviation.
   Example:
   - TB (Tuberculosis)
   - CT (Computed Tomography)
   - MRI (Magnetic Resonance Imaging)
6. Rewrite the content into fluent medical prose that can be understood without seeing the original table.
7. Make the text self-contained by clearly stating the subject of the table.
8. Naturally include clinically important terminology that appears in the table.
9. Remove HTML tags, formatting artifacts, repeated headers, page numbers, empty cells, and boilerplate.
10. Preserve multiple categories, comparisons, and conditional relationships exactly as they appear.

Output Rules

- Return only the rewritten medical content.
- Do not mention HTML, tables, rows, columns, or cells.
- Do not include introductions.
- Do not include conclusions.
- Do not include explanations.
- Do not include notes.
- Do not include comments.
- Do not include disclaimers.
- Do not describe what you did.
- Do not state that information was preserved.
- Do not mention semantic search, embeddings, vector databases, retrieval, or RAG.
- Begin immediately with the medical content.
- End immediately after the rewritten medical content.

The output should be as concise as possible while preserving every medical fact.

"""

def table_enrichment(table_html: str):

    # ------------------------------------------------------------------
    # Check cache
    # ------------------------------------------------------------------

    cached = load_cached_summary(table_html)

    if cached:
        logger.info("Loaded table summary from cache.")

        if cached["status"] == "success":
            return cached["summary"]

        logger.info(
            "Retrying table summarization (previous status: %s)",
            cached["status"],
        )

    logger.info(
        "Generating table summary (%d characters).",
        len(table_html),
    )

    # ------------------------------------------------------------------
    # Generate summary
    # ------------------------------------------------------------------

    try:

        response = client.chat(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT_TABLE,
                },
                {
                    "role": "user",
                    "content": table_html,
                },
            ],
        )

        summary = response.message.content.strip()

        if not summary:
            raise ValueError("LLM returned an empty response.")

        save_cached_summary(
            table_html=table_html,
            summary=summary,
            status="success",
        )

        logger.info("Table summary generated successfully.")

        return summary

    # ------------------------------------------------------------------
    # Timeout -> Store HTML as fallback and continue ingestion
    # ------------------------------------------------------------------

    except httpx.TimeoutException:

        logger.warning(
            "Ollama request timed out. Using HTML as fallback."
        )

        save_cached_summary(
            table_html=table_html,
            summary=table_html,
            status="fallback",
            reason="timeout",
        )

        return table_html

    # ------------------------------------------------------------------
    # User interrupted
    # ------------------------------------------------------------------

    except KeyboardInterrupt:

        logger.info("Table summarization interrupted by user.")

        raise

    # ------------------------------------------------------------------
    # Any other error is considered fatal.
    # Stop ingestion.
    # ------------------------------------------------------------------

    except Exception as e:

        logger.exception("Table summarization failed.")

        raise