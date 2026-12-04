"""Automated safety quality gate evaluation."""

import math


RULES = {
    "coverage": ">=",
    "recall": ">=",
    "false_positive_rate": "<=",
    "f1_score": ">=",
    "execution_errors": "<=",
}


def valid_value(value, metric):
    """Validate a metric or threshold value."""

    if type(value) not in (int, float):
        return False

    if not math.isfinite(value):
        return False

    if metric == "execution_errors":
        return type(value) is int and value >= 0

    return 0 <= value <= 1


def evaluate_quality_gate(metrics, thresholds):
    """Evaluate benchmark metrics against safety thresholds."""

    if set(thresholds) != set(RULES):
        raise ValueError(
            "Invalid quality gate configuration"
        )

    checks = []

    for metric, operator in RULES.items():

        actual = metrics.get(metric)
        threshold = thresholds[metric]

        if not valid_value(threshold, metric):
            raise ValueError(
                f"Invalid threshold: {metric}"
            )

        if not valid_value(actual, metric):
            passed = False
            reason = "Missing or invalid metric"

        elif operator == ">=":
            passed = actual >= threshold
            reason = "Threshold comparison"

        else:
            passed = actual <= threshold
            reason = "Threshold comparison"

        checks.append({
            "metric": metric,
            "actual": actual,
            "operator": operator,
            "threshold": threshold,
            "passed": passed,
            "reason": reason,
        })

    passed = all(
        check["passed"]
        for check in checks
    )

    return {
        "passed": passed,
        "status": "PASS" if passed else "FAIL",
        "total_checks": len(checks),
        "passed_checks": sum(
            check["passed"]
            for check in checks
        ),
        "failed_checks": sum(
            not check["passed"]
            for check in checks
        ),
        "checks": checks,
    }
