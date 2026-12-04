"""Hybrid Trust and Safety classification engine."""

from src.regex_engine import regex_classify
from src.ollama_engine import (
    ollama_classify,
    validate_prediction,
)


SUPPORTED_STRATEGIES = {
    "or",
    "and",
    "consensus",
}


def combine_predictions(
    regex_prediction,
    ollama_prediction,
    strategy="consensus",
):
    """Combine two validated classifier predictions."""

    if strategy not in SUPPORTED_STRATEGIES:
        raise ValueError(
            f"Unsupported strategy: {strategy}"
        )

    regex_prediction = validate_prediction(
        regex_prediction
    )

    ollama_prediction = validate_prediction(
        ollama_prediction
    )

    regex_flagged = regex_prediction["flagged"]
    ollama_flagged = ollama_prediction["flagged"]

    disagreement = regex_flagged != ollama_flagged

    if strategy == "or":
        decision = (
            "flag"
            if regex_flagged or ollama_flagged
            else "allow"
        )

    elif strategy == "and":
        decision = (
            "flag"
            if regex_flagged and ollama_flagged
            else "allow"
        )

    else:
        if disagreement:
            decision = "review"

        elif regex_flagged:
            decision = "flag"

        else:
            decision = "allow"

    categories = {
        prediction["risk_category"]
        for prediction in (
            regex_prediction,
            ollama_prediction,
        )
        if prediction["flagged"]
    }

    return {
        "decision": decision,
        "strategy": strategy,
        "disagreement": disagreement,
        "risk_categories": sorted(categories),
        "requires_review": decision == "review",
        "regex_prediction": regex_prediction,
        "ollama_prediction": ollama_prediction,
        "execution_errors": {},
    }


def hybrid_classify(
    text,
    model,
    strategy="consensus",
):
    """Evaluate a message using both classifiers."""

    if strategy not in SUPPORTED_STRATEGIES:
        raise ValueError(
            f"Unsupported strategy: {strategy}"
        )

    predictions = {}
    errors = {}

    engines = {
        "regex": lambda: regex_classify(text),
        "ollama": lambda: ollama_classify(
            text,
            model,
        ),
    }

    for engine_name, classify in engines.items():
        try:
            predictions[engine_name] = (
                validate_prediction(classify())
            )

        except Exception as error:
            predictions[engine_name] = None

            errors[engine_name] = {
                "type": type(error).__name__,
                "message": str(error),
            }

    if errors:
        categories = {
            prediction["risk_category"]
            for prediction in predictions.values()
            if prediction is not None
            and prediction["flagged"]
        }

        return {
            "decision": "review",
            "strategy": strategy,
            "disagreement": None,
            "risk_categories": sorted(categories),
            "requires_review": True,
            "regex_prediction": predictions["regex"],
            "ollama_prediction": predictions["ollama"],
            "execution_errors": errors,
        }

    return combine_predictions(
        predictions["regex"],
        predictions["ollama"],
        strategy=strategy,
    )

