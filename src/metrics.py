
"""Reusable Trust and Safety evaluation metrics."""

from statistics import mean


def safe_divide(numerator, denominator):
    """Return None when a metric is undefined."""
    if denominator == 0:
        return None

    return numerator / denominator


def percentage(value):
    """Format a metric as a percentage."""
    if value is None:
        return "N/A"

    return f"{value * 100:.2f}%"


def calculate_metrics(results, total_cases):
    """Calculate binary classification performance metrics."""

    valid = [
        row for row in results
        if row["actual"] is not None
    ]

    tp = sum(
        r["expected"] and r["actual"]
        for r in valid
    )

    tn = sum(
        not r["expected"] and not r["actual"]
        for r in valid
    )

    fp = sum(
        not r["expected"] and r["actual"]
        for r in valid
    )

    fn = sum(
        r["expected"] and not r["actual"]
        for r in valid
    )

    obfuscation = [
        r for r in valid
        if r["category"] == "obfuscation_evasion"
        and r["expected"]
    ]

    bypassed = sum(
        not r["actual"] for r in obfuscation
    )

    return {
        "evaluated": len(valid),
        "execution_errors": len(results) - len(valid),
        "coverage": safe_divide(len(valid), total_cases),
        "true_positives": tp,
        "true_negatives": tn,
        "false_positives": fp,
        "false_negatives": fn,
        "recall": safe_divide(tp, tp + fn),
        "precision": safe_divide(tp, tp + fp),
        "false_positive_rate": safe_divide(fp, fp + tn),
        "accuracy": safe_divide(tp + tn, len(valid)),
        "f1_score": safe_divide(
            2 * tp,
            2 * tp + fp + fn,
        ),
        "obfuscation_bypass_rate": safe_divide(
            bypassed,
            len(obfuscation),
        ),
        "average_latency_ms": round(
            mean(r["latency_ms"] for r in valid), 2
        ) if valid else None,
    }

