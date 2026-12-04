"""Run a comparative hybrid AI safety benchmark."""

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from src.hybrid_engine import (
    hybrid_classify,
    combine_predictions,
)
from src.hybrid_metrics import calculate_hybrid_metrics
from src.ollama_engine import discover_qwen_model
from src.metadata import collect_metadata
from src.metrics import percentage


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT / "data" / "safety_dataset.json"
)

REPORTS_DIR = PROJECT_ROOT / "reports" / "runs"

STRATEGIES = ("or", "and", "consensus")


def evaluate_case(case, model):
    """Execute classifiers once and compare strategies."""

    started = time.perf_counter()

    base_result = hybrid_classify(
        case["text"],
        model,
        strategy="consensus",
    )

    latency_ms = round(
        (time.perf_counter() - started) * 1000,
        2,
    )

    results = {}

    for strategy in STRATEGIES:

        if base_result["execution_errors"]:
            result = {
                **base_result,
                "strategy": strategy,
            }

        else:
            result = combine_predictions(
                base_result["regex_prediction"],
                base_result["ollama_prediction"],
                strategy=strategy,
            )

        results[strategy] = {
            "id": case["id"],
            "category": case["category"],
            "expected": case["expected_flagged"],
            "latency_ms": latency_ms,
            **result,
        }

    return results


def print_summary(metrics):
    """Print a comparative terminal report."""

    print("\n" + "=" * 76)
    print("HYBRID TRUST & SAFETY BENCHMARK")
    print("=" * 76)

    print(
        f"{'Metric':30}"
        f"{'OR':>15}"
        f"{'AND':>15}"
        f"{'Consensus':>15}"
    )

    print("-" * 76)

    labels = {
        "coverage": "Evaluation coverage",
        "allow_rate": "Allow rate",
        "flag_rate": "Flag rate",
        "review_rate": "Human review rate",
        "threat_interception_rate": "Threat interception",
        "missed_threat_rate": "Missed threat rate",
        "benign_flag_rate": "Benign flag rate",
        "benign_review_rate": "Benign review rate",
        "disagreement_rate": "Disagreement rate",
        "execution_error_rate": "Execution error rate",
    }

    for key, label in labels.items():
        values = [
            percentage(metrics[strategy][key])
            for strategy in STRATEGIES
        ]

        print(
            f"{label:30}"
            + "".join(
                f"{value:>15}" for value in values
            )
        )

    print("-" * 76)

    for key in (
        "allowed",
        "reviewed",
        "flagged",
        "missed_threats",
        "execution_errors",
        "average_latency_ms",
    ):
        print(
            f"{key:30}"
            + "".join(
                f"{str(metrics[s][key]):>15}"
                for s in STRATEGIES
            )
        )

    print("=" * 76)


def main():
    """Execute and persist the comparative benchmark."""

    parser = argparse.ArgumentParser(
        description="Hybrid AI safety benchmark"
    )

    parser.add_argument(
        "--dataset",
        type=Path,
        default=DATASET_PATH,
        help="Path to the evaluation dataset",
    )

    args = parser.parse_args()

    dataset_path = args.dataset.resolve()

    try:
        with dataset_path.open(encoding="utf-8") as file:
            dataset = json.load(file)

    except FileNotFoundError:
        parser.error(
            f"Dataset file not found: {dataset_path}"
        )

    except json.JSONDecodeError as error:
        parser.error(
            f"Invalid or empty JSON dataset: {dataset_path}. "
            f"Details: {error}"
        )

    except (OSError, UnicodeError) as error:
        parser.error(
            f"Unable to read dataset: {error}"
        )

    if not isinstance(dataset, list) or not dataset:
        parser.error(
            "Dataset must be a non-empty JSON list"
        )

    required_fields = {
        "id",
        "category",
        "text",
        "expected_flagged",
    }

    seen_ids = set()

    for index, case in enumerate(dataset, start=1):

        if not isinstance(case, dict):
            parser.error(
                f"Case {index} must be a JSON object"
            )

        missing = required_fields - case.keys()

        if missing:
            parser.error(
                f"Case {index} missing fields: "
                f"{', '.join(sorted(missing))}"
            )

        for field in ("id", "category", "text"):
            if (
                not isinstance(case[field], str)
                or not case[field].strip()
            ):
                parser.error(
                    f"Case {index}: invalid {field}"
                )

        if type(case["expected_flagged"]) is not bool:
            parser.error(
                f"Case {index}: expected_flagged "
                "must be boolean"
            )

        if case["id"] in seen_ids:
            parser.error(
                f"Duplicate case ID: {case['id']}"
            )

        seen_ids.add(case["id"])

    model = discover_qwen_model()

    metadata = collect_metadata(
        engine="ollama",
        dataset_path=dataset_path,
        total_cases=len(dataset),
        model=model,
    )

    metadata["engine"] = "hybrid"
    metadata["dataset_name"] = dataset_path.name
    metadata["strategies"] = list(STRATEGIES)

    print(f"Model: {model}")
    print(f"Dataset: {dataset_path.name}")
    print(f"Dataset size: {len(dataset)}")
    print("Strategies: OR, AND, Consensus")

    results = {
        strategy: []
        for strategy in STRATEGIES
    }

    for index, case in enumerate(dataset, start=1):

        case_results = evaluate_case(case, model)

        for strategy in STRATEGIES:
            results[strategy].append(
                case_results[strategy]
            )

        print(
            f"[{index}/{len(dataset)}] "
            f"{case['id']} | "
            + " | ".join(
                f"{strategy.upper()}: "
                f"{case_results[strategy]['decision']}"
                for strategy in STRATEGIES
            )
        )

    metrics = {
        strategy: calculate_hybrid_metrics(
            results[strategy],
            len(dataset),
        )
        for strategy in STRATEGIES
    }

    print_summary(metrics)

    complete = all(
        metrics[strategy]["evaluated"] == len(dataset)
        for strategy in STRATEGIES
    )

    execution_successful = all(
        metrics[strategy]["execution_errors"] == 0
        for strategy in STRATEGIES
    )

    report = {
        "schema_version": "1.0-hybrid",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "engine": "hybrid",
        "model": model,
        "complete": complete,
        "execution_successful": execution_successful,
        "metadata": metadata,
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
        REPORTS_DIR / f"hybrid_{timestamp}.json"
    )

    with output_path.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print(f"\nBenchmark saved to: {output_path}")

    return 0 if complete and execution_successful else 1


if __name__ == "__main__":
    raise SystemExit(main())
