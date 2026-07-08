def consolidate_context(chunks):

    if not chunks:
        return []

    consolidated = []

    current = chunks[0].copy()

    for chunk in chunks[1:]:

        current_meta = current["metadata"]
        next_meta = chunk["metadata"]

        same_document = (
            current_meta["source"]
            == next_meta["source"]
        )

        same_heading = (
            current_meta["heading"]
            == next_meta["heading"]
        )

        adjacent = (
            next_meta["doc_chunk_index"]
            == current_meta["doc_chunk_index"] + 1
        )

        if (
            same_document
            and same_heading
            and adjacent
        ):

            current["text"] += (
                "\n\n"
                + chunk["text"]
            )

            continue

        consolidated.append(current)

        current = chunk.copy()

    consolidated.append(current)

    return consolidated