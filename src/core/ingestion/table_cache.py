import hashlib
import json

from src.config import TABLE_CACHE_DIR

TABLE_CACHE_DIR.mkdir(parents=True, exist_ok=True)


def get_cache_path(table_html: str):
    """
    Returns the cache file path for a table using the SHA256 hash
    of its HTML representation.
    """
    table_hash = hashlib.sha256(
        table_html.encode("utf-8")
    ).hexdigest()

    return TABLE_CACHE_DIR / f"{table_hash}.json"


def load_cached_summary(table_html: str):
    """
    Load the cached table summary.

    Returns:
        dict | None

        Example:
        {
            "status": "success",
            "reason": None,
            "summary": "..."
        }
    """
    cache_path = get_cache_path(table_html)

    if not cache_path.exists():
        return None

    with open(cache_path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_cached_summary(
    table_html: str,
    summary: str | None,
    status: str,
    reason: str | None = None,
):
    """
    Save a table summary to cache.

    Status values:
        success  - LLM generated a summary.
        fallback - HTML stored because summarization timed out.
        error    - Summarization failed unexpectedly.
    """
    cache_path = get_cache_path(table_html)

    cache_data = {
        "status": status,
        "reason": reason,
        "summary": summary,
    }

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(
            cache_data,
            f,
            ensure_ascii=False,
            indent=2,
        )