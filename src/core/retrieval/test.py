

from src.core.retrieval import retrieve

results = retrieve(
    query="Diagnostic investigations for pulmonary TB?",
    limit=5,
)

for idx, result in enumerate(results, start=1):

    print("\n")
    print("=" * 100)

    print(
        f"Result #{idx}"
    )

    print(
        f"Score: {result['score']}"
    )

    print(
        f"Metadata: {result['metadata']}"
    )

    print(
        f"Text: {result['text'][:500]}"
    )

    # print(
    #     f"Text: {result['embedding_text']}"
    # )