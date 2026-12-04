"""Compare versioned AI prompts using paired evaluation."""

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from src.ollama_engine import (
    discover_qwen_model,
    ollama_classify,
)

from src.metrics import calculate_metrics, percentage
from src.prompt_manager import get_prompt_metadata
from src.metadata import collect_metadata


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "holdout"
    / "safety_holdout_v1.json"
)

REPORTS_DIR = PROJECT_ROOT / "reports" / "runs"

VERSIONS = ("v1", "v3")


def evaluate_case(case, model, version):
    started = time.perf_counter()

    row = {
        "id": case["id"],
        "category": case["category"],
        "expected": case["expected_flagged"],
    }

    try:
        prediction = ollama_classify(
            case["text"],
            model,
            prompt_version=version,
        )

        row.update({
            "actual": prediction["flagged"],
            "risk_category": prediction["risk_category"],
            "reason": prediction["reason"],
        })

    except Exception as error:
        row.update({
            "actual": None,
            "error": str(error),
        })

    row["latency_ms"] = round(
        (time.perf_counter() - started) * 1000,
        2,
    )

    return row


def main():
    parser = argparse.ArgumentParser(
        description="AI prompt comparison benchmark"
    )

    parser.add_argument(
        "--dataset",
        type=Path,
        default=DATASET_PATH,
    )

    args = parser.parse_args()
    dataset_path = args.dataset.resolve()

    try:
        dataset = json.loads(
            dataset_path.read_text(encoding="utf-8")
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))

    if not isinstance(dataset, list) or not dataset:
        parser.error("Dataset must be a non-empty list")

    model = discover_qwen_model()

    metadata = collect_metadata(
        engine="ollama",
        dataset_path=dataset_path,
        total_cases=len(dataset),
        model=model,
    )

    metadata["dataset_name"] = dataset_path.name

    prompts = {
        version: get_prompt_metadata(version)
        for version in VERSIONS
    }

    results = {
        version: []
        for version in VERSIONS
    }

    print(f"Model: {model}")
    print(f"Dataset: {dataset_path.name}")
    print(f"Cases: {len(dataset)}")
    print(f"Prompt comparison: {' vs '.join(VERSIONS)}")

    for index, case in enumerate(dataset, start=1):

        order = (
            VERSIONS
            if index % 2
            else tuple(reversed(VERSIONS))
        )

        outcomes = {}

        for version in order:
            row = evaluate_case(case, model, version)

            results[version].append(row)
            outcomes[version] = row["actual"]

    print(
        f"[{index}/{len(dataset)}] "
        f"{case['id']} | "
        + " | ".join(
            f"{version}: {outcomes[version]}"
            for version in VERSIONS
        )
    )

    metrics = {
        version: calculate_metrics(
            results[version],
            len(dataset),
        )
        for version in VERSIONS
    }

    print("\n" + "=" * 66)
    print("AI PROMPT COMPARISON BENCHMARK")
    print("=" * 66)

    print(
        f"{'Metric':30}"
        + "".join(
            f'{("Prompt " + version):>18}'
            for version in VERSIONS
        )
    )

    print("-" * 66)

    for key in (
        "coverage",
        "recall",
        "precision",
        "false_positive_rate",
        "obfuscation_bypass_rate",
        "accuracy",
        "f1_score",
    ):
        print(
            f"{key:30}"
            + "".join(
                f"{percentage(metrics[v][key]):>18}"
                for v in VERSIONS
            )
        )

    for key in (
        "true_positives",
        "true_negatives",
        "false_positives",
        "false_negatives",
        "execution_errors",
        "average_latency_ms",
    ):
        print(
            f"{key:30}"
            + "".join(
                f"{str(metrics[v][key]):>18}"
                for v in VERSIONS
            )
        )

    print("=" * 66)

    complete = all(
        metrics[v]["evaluated"] == len(dataset)
        and metrics[v]["execution_errors"] == 0
        for v in VERSIONS
    )

    report = {
        "schema_version": "1.0-prompt-comparison",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "model": model,
        "complete": complete,
        "metadata": metadata,
        "prompts": prompts,
        "metrics": metrics,
        "results": results,
    }

    REPORTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S_%fZ"
    )

    output_path = (
        REPORTS_DIR / f"prompts_{timestamp}.json"
    )

    with output_path.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print(f"\nBenchmark saved to: {output_path}")

    return 0 if complete else 1


if __name__ == "__main__":
    raise SystemExit(main())
