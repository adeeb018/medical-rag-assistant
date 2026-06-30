def retrieval_metrics(expected, chunks):

    expected = {
        (s["source"], s["page"])
        for s in expected
    }

    retrieved = {
        (
            c["metadata"]["source"],
            c["metadata"]["page"],
        )
        for c in chunks
    }

    hits = expected & retrieved

    missing = expected - retrieved

    extra = retrieved - expected

    return {

        "hits": len(hits),

        "expected": len(expected),

        "retrieved": len(retrieved),

        "recall": len(hits) / len(expected),

        "precision": len(hits) / len(retrieved),

        "missing": missing,

        "extra": extra,
    }