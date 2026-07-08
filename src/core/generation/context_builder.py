from typing import List, Dict, Any


DIVIDER = "\n" + "=" * 100 + "\n"


def build_context(results: List[Dict[str, Any]]) -> str:
    """
    Convert retrieved chunks into a clean context for the LLM.

    Parameters
    ----------
    results : list
        Output returned by retrieve()

    Returns
    -------
    str
        Formatted context string.
    """

    if not results:
        return ""

    context_parts = []

    for index, result in enumerate(results, start=1):

        metadata = result.get("metadata", {})

        source = metadata.get("source", "Unknown")
        page = metadata.get("page", "Unknown")
        heading = metadata.get("heading", "Unknown")
        labels = metadata.get("labels", [])

        if isinstance(labels, list):
            labels = ", ".join(labels)

        text = result.get("text", "").strip()

        chunk = (
            f"Source : {source}\n"
            f"Page   : {page}\n"
            f"Heading: {heading}\n"
            f"{text}"
        )

        context_parts.append(chunk)

    return DIVIDER.join(context_parts)