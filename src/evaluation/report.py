from datetime import datetime
from pathlib import Path


def create_report_folder(experiment: str) -> Path:
    """
    Create a timestamped folder for one evaluation run.
    """

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    folder = (
        Path("src/evaluation/reports")
        / f"{experiment}_{timestamp}"
    )

    folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    return folder


def append_dataset_report(
    folder: Path,
    result: dict,
    metrics: dict,
):
    """
    Append one evaluated question to its dataset report.
    """

    dataset_file = (
        folder / f"{result['dataset']}.md"
    )

    first_write = not dataset_file.exists()

    with open(
        dataset_file,
        "a",
        encoding="utf-8",
    ) as f:

        if first_write:

            f.write(f"# {result['dataset']}\n\n")

        f.write("=" * 80 + "\n")
        f.write(f"Question : {result['question']}\n\n")

        f.write(
            f"Recall    : {metrics['recall']:.2%}\n"
        )

        f.write(
            f"Precision : {metrics['precision']:.2%}\n\n"
        )

        f.write("Expected Sources\n")

        for source in result["expected_sources"]:

            f.write(
                f"- {source['source']} "
                f"(Page {source['page']})\n"
            )

        f.write("\n")

        f.write("Reranked\n")

        for chunk in result["reranked"]:

            metadata = chunk["metadata"]

            f.write(
                f"- {chunk['score']:.3f} | "
                f"{metadata['source']} | "
                f"Page {metadata['page']}\n"
            )

        f.write("\n")

        if len(result["reranked"]) != len(result["consolidated"]):
            f.write("Context Consolidation\n")
            f.write(
                f"Reranked Chunks     : {len(result['reranked'])}\n"
            )
            f.write(
                f"Consolidated Chunks : {len(result['consolidated'])}\n\n"
            )
            for chunk in result["consolidated"]:
                if chunk.get("merged_count", 1) <= 1:
                    continue
                metadata = chunk["metadata"]

                f.write(
                    f"- {metadata['source']} | "
                    f"Page {metadata['page']} | "
                    f"Chunk {metadata['doc_chunk_index']} | "
                    f"Heading: {metadata['heading']} | "
                    f"{chunk['merged_count']} chunks merged\n"
                )
            f.write("\n")

        if metrics["missing"]:

            f.write("Missing\n")

            for source, page in metrics["missing"]:

                f.write(
                    f"- {source} "
                    f"(Page {page})\n"
                )

            f.write("\n")

        if metrics["extra"]:

            f.write("Extra\n")

            for source, page in metrics["extra"]:

                f.write(
                    f"- {source} "
                    f"(Page {page})\n"
                )

            f.write("\n")

        f.write("Answer\n\n")
        f.write(result["answer"])
        f.write("\n\n")


def update_summary(
    summary: dict,
    result: dict,
    metrics: dict,
):
    """
    Update running statistics.
    """

    dataset = result["dataset"]

    if "overall" not in summary:

        summary["overall"] = {
            "questions": 0,
            "recall": 0.0,
            "precision": 0.0,
        }

    if "datasets" not in summary:

        summary["datasets"] = {}

    if dataset not in summary["datasets"]:

        summary["datasets"][dataset] = {
            "questions": 0,
            "recall": 0.0,
            "precision": 0.0,
        }

    summary["overall"]["questions"] += 1
    summary["overall"]["recall"] += metrics["recall"]
    summary["overall"]["precision"] += metrics["precision"]

    summary["datasets"][dataset]["questions"] += 1
    summary["datasets"][dataset]["recall"] += metrics["recall"]
    summary["datasets"][dataset]["precision"] += metrics["precision"]


def save_summary(
    folder: Path,
    summary: dict,
):
    """
    Save evaluation summary.
    """

    report = []

    report.append("# Evaluation Summary")
    report.append("")

    overall = summary["overall"]

    report.append(
        f"Datasets Evaluated : {len(summary['datasets'])}"
    )

    report.append(
        f"Questions Evaluated : {overall['questions']}"
    )

    report.append("")

    report.append(
        "| Dataset | Questions | Recall | Precision |"
    )

    report.append(
        "|----------|----------:|-------:|----------:|"
    )

    for dataset, stats in sorted(summary["datasets"].items()):

        recall = (
            stats["recall"]
            / stats["questions"]
        )

        precision = (
            stats["precision"]
            / stats["questions"]
        )

        report.append(
            f"| {dataset} | "
            f"{stats['questions']} | "
            f"{recall:.2%} | "
            f"{precision:.2%} |"
        )

    report.append("")
    report.append("---")
    report.append("")

    overall_recall = (
        overall["recall"]
        / overall["questions"]
    )

    overall_precision = (
        overall["precision"]
        / overall["questions"]
    )

    report.append(
        f"Average Recall : {overall_recall:.2%}"
    )

    report.append(
        f"Average Precision : {overall_precision:.2%}"
    )

    (folder / "summary.md").write_text(
        "\n".join(report),
        encoding="utf-8",
    )

    print()
    print("=" * 80)
    print("Reports saved")
    print("=" * 80)
    print(folder)