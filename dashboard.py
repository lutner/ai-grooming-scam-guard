"""Local AI safety evaluation dashboard."""

import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st

from src.quality_gate import evaluate_quality_gate


PROJECT_ROOT = Path(__file__).resolve().parent
REPORTS_DIR = Path(
    os.environ.get(
        "SAFETY_REPORTS_DIR",
        str(PROJECT_ROOT / "reports" / "runs"),
    )
)

CONFIG_PATH = Path(
    os.environ.get(
        "SAFETY_CONFIG_PATH",
        str(
            PROJECT_ROOT
            / "config"
            / "safety_thresholds.json"
        ),
    )
)


st.set_page_config(
    page_title="AI Grooming & Scam Guard",
    page_icon="🛡️",
    layout="wide",
)


def load_reports(pattern):
    """Load available benchmark reports."""

    reports = {}

    directories = [REPORTS_DIR]

    if "SAFETY_REPORTS_DIR" not in os.environ:
        directories.append(
            PROJECT_ROOT / "reports" / "evidence"
        )

    paths = [
        path
        for directory in directories
        for path in directory.glob(pattern)
    ]

    for path in sorted(
        paths,
        key=lambda item: item.name,
        reverse=True,
    ):
        try:
            report = json.loads(
                path.read_text(encoding="utf-8")
            )

            if (
                isinstance(report, dict)
                and isinstance(
                    report.get("metrics"), dict
                )
            ):
                reports[path.name] = report

        except (OSError, ValueError) as error:
            st.warning(
                f"Could not load {path.name}: {error}"
            )

    return reports


def select_report(reports, key):
    """Select an available benchmark report."""

    if not reports:
        st.info("No benchmark reports available.")
        return None

    selected = st.selectbox(
        "Select benchmark report",
        options=list(reports),
        key=key,
    )

    return reports[selected]


def format_percentage(value):
    """Format a metric as a percentage."""

    if value is None:
        return "N/A"

    return f"{value * 100:.2f}%"


def show_report_metadata(report):
    """Display benchmark provenance."""

    metadata = report.get("metadata", {})

    st.caption(
        f"Model: {report.get('model', 'Unknown')} | "
        f"Dataset: "
        f"{metadata.get('dataset_name', 'Unknown')} | "
        f"Timestamp: "
        f"{report.get('timestamp', 'Unknown')}"
    )

    if report.get("complete") is not True:
        st.warning("This benchmark is incomplete.")

    if report.get("execution_successful") is False:
        st.error("Benchmark execution failed.")

    with st.expander("Reproducibility metadata"):
        st.json(metadata)


def show_overview(prompt_reports, hybrid_reports):
    """Display the project overview."""

    st.header("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Prompt Reports",
        len(prompt_reports),
    )

    col2.metric(
        "Hybrid Reports",
        len(hybrid_reports),
    )

    col3.metric(
        "Total Reports",
        len(prompt_reports) + len(hybrid_reports),
    )

    st.subheader("Project Architecture")

    st.code(
        "Input Message\n"
        "    |\n"
        "    +--> Regex Engine\n"
        "    +--> Qwen / Ollama Engine\n"
        "    |\n"
        "Hybrid Decision Engine\n"
        "    |\n"
        "Benchmark & Metrics\n"
        "    |\n"
        "Safety Quality Gate",
        language="text",
    )

    st.info(
        "Software quality and AI safety performance "
        "are evaluated separately."
    )


def show_prompt_comparison(reports):
    """Display prompt benchmark comparisons."""

    st.header("Prompt Performance Comparison")

    report = select_report(
        reports,
        "prompt_report",
    )

    if report is None:
        return

    show_report_metadata(report)

    metrics = report["metrics"]

    columns = st.columns(len(metrics))

    for column, (version, values) in zip(
        columns,
        metrics.items(),
    ):
        column.metric(
            f"{version.upper()} Recall",
            format_percentage(values.get("recall")),
        )

    rows = []

    for version, values in metrics.items():
        rows.append({
            "Prompt": version,
            "Recall": values["recall"] * 100,
            "Precision": values["precision"] * 100,
            "Accuracy": values["accuracy"] * 100,
            "F1 Score": values["f1_score"] * 100,
        })

    chart_data = pd.DataFrame(rows).set_index(
        "Prompt"
    )

    st.bar_chart(chart_data)

    st.subheader("Detailed Metrics")

    st.dataframe(
        pd.DataFrame(metrics),
    )

    st.subheader("Misclassified Cases")

    version = st.selectbox(
        "Prompt version",
        options=list(metrics),
        key="error_prompt_version",
    )

    results = report.get("results", {}).get(
        version,
        [],
    )

    errors = [
        row
        for row in results
        if row.get("actual") is not None
        and row["actual"] != row["expected"]
    ]

    st.metric("Misclassified Cases", len(errors))

    if errors:
        st.dataframe(pd.DataFrame(errors))
    else:
        st.success("No misclassified cases.")


def show_hybrid_comparison(reports):
    """Display hybrid strategy comparisons."""

    st.header("Hybrid Benchmark Explorer")

    report = select_report(
        reports,
        "hybrid_report",
    )

    if report is None:
        return

    show_report_metadata(report)

    metrics = report["metrics"]

    rows = []

    for strategy, values in metrics.items():
        rows.append({
            "Strategy": strategy.upper(),
            "Threat Interception": (
                values["threat_interception_rate"]
                * 100
            ),
            "Review Rate": (
                values["review_rate"] * 100
            ),
            "Benign Flag Rate": (
                values["benign_flag_rate"] * 100
            ),
        })

    chart_data = pd.DataFrame(rows).set_index(
        "Strategy"
    )

    st.bar_chart(chart_data)

    st.subheader("Detailed Metrics")

    st.dataframe(pd.DataFrame(metrics))

    st.warning(
        "Threat interception includes messages "
        "routed to human review. It does not "
        "represent confirmed threat detection."
    )


def show_quality_gate(reports):
    """Evaluate saved prompt benchmark metrics."""

    st.header("AI Safety Quality Gates")

    report = select_report(
        reports,
        "quality_report",
    )

    if report is None:
        return

    show_report_metadata(report)

    if report.get("complete") is not True:
        st.error("Incomplete benchmark rejected.")
        return

    if report.get("execution_successful") is False:
        st.error("Failed benchmark rejected.")
        return

    try:
        config = json.loads(
            CONFIG_PATH.read_text(
                encoding="utf-8"
            )
        )

        thresholds = config["thresholds"]

        for version, metrics in report[
            "metrics"
        ].items():

            st.subheader(f"Prompt {version}")

            result = evaluate_quality_gate(
                metrics,
                thresholds,
            )

            if result["passed"]:
                st.success("Quality Gate: PASS")
            else:
                st.error("Quality Gate: FAIL")

            col1, col2 = st.columns(2)

            col1.metric(
                "Passed Checks",
                result["passed_checks"],
            )

            col2.metric(
                "Failed Checks",
                result["failed_checks"],
            )

            st.dataframe(
                pd.DataFrame(result["checks"])
            )

    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        OverflowError,
    ) as error:
        st.error(
            f"Quality gate evaluation failed: {error}"
        )


def main():
    """Run the dashboard application."""

    st.title("AI Grooming & Scam Guard")

    st.caption(
        "Local Trust & Safety Evaluation Platform"
    )

    st.sidebar.header("Navigation")

    page = st.sidebar.radio(
        "Select page",
        [
            "Overview",
            "Hybrid Benchmarks",
            "Prompt Comparison",
            "Safety Quality Gates",
        ],
    )

    st.sidebar.divider()

    st.sidebar.warning(
        "Experimental system. "
        "Not production-ready."
    )

    prompt_reports = load_reports(
        "prompts_*.json"
    )

    hybrid_reports = load_reports(
        "hybrid_*.json"
    )

    if page == "Overview":
        show_overview(
            prompt_reports,
            hybrid_reports,
        )

    elif page == "Hybrid Benchmarks":
        show_hybrid_comparison(hybrid_reports)

    elif page == "Prompt Comparison":
        show_prompt_comparison(prompt_reports)

    else:
        show_quality_gate(prompt_reports)


if __name__ == "__main__":
    main()