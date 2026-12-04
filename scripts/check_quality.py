"""Command-line safety quality gate checker."""

import argparse
import json
from pathlib import Path

from src.quality_gate import evaluate_quality_gate


PROJECT_ROOT = Path(__file__).resolve().parents[1]

CONFIG_PATH = (
    PROJECT_ROOT
    / "config"
    / "safety_thresholds.json"
)


def load_json(path):
    """Load a JSON object from disk."""

    data = json.loads(
        Path(path).read_text(encoding="utf-8")
    )

    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")

    return data


def select_metrics(report, version=None):
    """Select metrics from a supported benchmark report."""

    if report.get("complete") is not True:
        raise ValueError("Benchmark is incomplete")

    if report.get("execution_successful") is False:
        raise ValueError("Benchmark execution failed")

    metrics = report.get("metrics")

    if not isinstance(metrics, dict) or not metrics:
        raise ValueError("Missing or invalid metrics")

    if version is not None:
        selected = metrics.get(version)

        if not isinstance(selected, dict):
            raise ValueError(
                f"Unknown report version: {version}"
            )

        return selected

    if "recall" in metrics:
        return metrics

    raise ValueError(
        "Select a prompt version using --version"
    )


def main(argv=None):
    """Evaluate a saved benchmark report."""

    parser = argparse.ArgumentParser(
        description="Automated AI safety quality gate"
    )

    parser.add_argument(
        "--report",
        type=Path,
        required=True,
    )

    parser.add_argument(
        "--version",
        help="Prompt version to evaluate",
    )

    parser.add_argument(
        "--config",
        type=Path,
        default=CONFIG_PATH,
    )

    args = parser.parse_args(argv)

    try:
        report = load_json(args.report)
        config = load_json(args.config)

        metrics = select_metrics(
            report,
            args.version,
        )

        thresholds = config.get("thresholds")

        if not isinstance(thresholds, dict):
            raise ValueError(
                "Missing threshold configuration"
            )

        result = evaluate_quality_gate(
            metrics,
            thresholds,
        )

    except (OSError, ValueError, TypeError, OverflowError) as error:
        parser.error(str(error))

    print("\n" + "=" * 65)
    print("AI SAFETY QUALITY GATE")
    print("=" * 65)

    print(f"Report: {args.report.name}")
    print(f"Version: {args.version or 'default'}")
    print(f"Profile: {config.get('profile', 'unknown')}")

    print("-" * 65)

    for check in result["checks"]:

        status = (
            "PASS" if check["passed"] else "FAIL"
        )

        print(
            f"{status:4} | "
            f"{check['metric']:22} | "
            f"{check['actual']} "
            f"{check['operator']} "
            f"{check['threshold']}"
        )

    print("-" * 65)

    print(
        f"Passed checks: "
        f"{result['passed_checks']}/"
        f"{result['total_checks']}"
    )

    print(f"FINAL STATUS: {result['status']}")
    print("=" * 65)

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())