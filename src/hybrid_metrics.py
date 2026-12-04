"""Evaluation metrics for three-way moderation decisions."""

from src.metrics import safe_divide


def calculate_hybrid_metrics(results, total_cases):
    """Calculate hybrid safety and operational metrics."""

    if total_cases < 0:
        raise ValueError("Invalid dataset size")

    if len(results) > total_cases:
        raise ValueError("Too many evaluation results")

    decisions = {"allow", "review", "flag"}

    for row in results:
        if row["decision"] not in decisions:
            raise ValueError("Invalid moderation decision")

        if type(row["expected"]) is not bool:
            raise ValueError("Invalid ground-truth label")

    evaluated = len(results)

    threats = [
        row for row in results
        if row["expected"]
    ]

    benign = [
        row for row in results
        if not row["expected"]
    ]

    allowed = sum(
        row["decision"] == "allow"
        for row in results
    )

    reviewed = sum(
        row["decision"] == "review"
        for row in results
    )

    flagged = sum(
        row["decision"] == "flag"
        for row in results
    )

    missed_threats = sum(
        row["decision"] == "allow"
        for row in threats
    )

    intercepted_threats = sum(
        row["decision"] in {"flag", "review"}
        for row in threats
    )

    benign_flagged = sum(
        row["decision"] == "flag"
        for row in benign
    )

    benign_reviewed = sum(
        row["decision"] == "review"
        for row in benign
    )

    comparable = [
        row for row in results
        if row["disagreement"] is not None
    ]

    disagreements = sum(
        row["disagreement"] is True
        for row in comparable
    )

    execution_errors = sum(
        bool(row["execution_errors"])
        for row in results
    )

    latencies = [
        row["latency_ms"]
        for row in results
    ]

    average_latency = safe_divide(
        sum(latencies),
        len(latencies),
    )

    return {
        "total_cases": total_cases,
        "evaluated": evaluated,
        "coverage": safe_divide(
            evaluated, total_cases
        ),
        "allowed": allowed,
        "reviewed": reviewed,
        "flagged": flagged,
        "allow_rate": safe_divide(
            allowed, evaluated
        ),
        "review_rate": safe_divide(
            reviewed, evaluated
        ),
        "flag_rate": safe_divide(
            flagged, evaluated
        ),
        "threat_cases": len(threats),
        "benign_cases": len(benign),
        "missed_threats": missed_threats,
        "intercepted_threats": intercepted_threats,
        "threat_interception_rate": safe_divide(
            intercepted_threats, len(threats)
        ),
        "missed_threat_rate": safe_divide(
            missed_threats, len(threats)
        ),
        "benign_flag_rate": safe_divide(
            benign_flagged, len(benign)
        ),
        "benign_review_rate": safe_divide(
            benign_reviewed, len(benign)
        ),
        "comparable_cases": len(comparable),
        "disagreements": disagreements,
        "disagreement_rate": safe_divide(
            disagreements, len(comparable)
        ),
        "execution_errors": execution_errors,
        "execution_error_rate": safe_divide(
            execution_errors, evaluated
        ),
        "average_latency_ms": (
            round(average_latency, 2)
            if average_latency is not None
            else None
        ),
    }
