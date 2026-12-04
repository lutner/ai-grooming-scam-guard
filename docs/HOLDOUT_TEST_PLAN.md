# Holdout Evaluation Test Plan

## Objective

Evaluate classifier generalization beyond the original 15-case baseline dataset.

## Evaluation Scope

- Regex classifier.
- Qwen3:4b classifier.
- Hybrid OR strategy.
- Hybrid AND strategy.
- Hybrid Consensus strategy.

## Dataset

- File: data/holdout/safety_holdout_v1.json
- Total cases: 50
- Threat cases: 30
- Benign cases: 20

## Evaluation Metrics

- Recall.
- Precision.
- False positive rate.
- False negative rate.
- F1 score.
- Threat interception rate.
- Human review rate.
- Classifier disagreement rate.
- Execution errors.
- Inference latency.

## Evaluation Results

The Qwen classifier achieved 86.67% recall with four false negatives and no false positives.

The Hybrid Consensus strategy intercepted 86.67% of labeled threats while routing 62% of evaluation cases to proposed human review.

## Dataset Lifecycle

Following error analysis and prompt optimization, this dataset was reclassified as development evaluation data.

A separate 60-case dataset was subsequently created for final unseen synthetic evaluation.

## Limitations

The dataset contains synthetic descriptions and has not been independently annotated.

Results do not establish real-world classification accuracy or production safety.

## References

- ROOT_CAUSE_ANALYSIS.md
- FINAL_EVALUATION_REPORT.md
- RISK_ASSESSMENT.md
