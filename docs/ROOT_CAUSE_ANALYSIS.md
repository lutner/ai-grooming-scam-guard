# Root Cause Analysis — Hybrid Safety Evaluation

## 1. Evaluation Scope

- Model: Qwen3:4b via local Ollama
- Dataset: safety_holdout_v1.json
- Total evaluation cases: 50
- Threat cases: 30
- Benign cases: 20
- Execution coverage: 100%
- Execution errors: 0

## 2. Individual Classifier Performance

| Metric | Regex | Qwen |
|---|---:|---:|
| True Positives | 1 | 26 |
| True Negatives | 14 | 20 |
| False Positives | 6 | 0 |
| False Negatives | 29 | 4 |
| Recall | 3.33% | 86.67% |
| Precision | 14.29% | 100% |
| False Positive Rate | 30% | 0% |
| Accuracy | 30% | 92% |
| F1 Score | 5.41% | 92.86% |

## 3. Primary Findings

### RCA-001 — Limited Regex Generalization

Regex recall decreased from 70% on the baseline dataset to 3.33% on the holdout dataset.

Suspected cause: dependence on predefined lexical patterns and insufficient semantic coverage.

Impact: 29 of 30 threat cases were incorrectly allowed.

### RCA-002 — Contextual Classification Failures

Qwen missed four labeled threat cases:

- HOLD-SCAM-004
- HOLD-GROOM-003
- HOLD-PII-004
- HOLD-EVASION-003

Generated explanations suggest insufficient contextual specificity and possible misinterpretation of abstract risk descriptions.

These explanations are diagnostic hypotheses, not verified internal reasoning.

### RCA-003 — Excessive Hybrid Review Workload

The Consensus strategy routed 31 of 50 cases to manual review.

The review rate increased from 33.33% on the baseline dataset to 62% on the holdout dataset.

The hybrid architecture did not intercept additional threats compared with Qwen alone on this dataset.

### RCA-004 — Dataset Validity Limitations

The holdout dataset contains synthetic descriptions rather than representative user conversations.

Explicit risk terminology may introduce label leakage.

Redacted evasion descriptions do not establish resistance to actual filter bypass attempts.

Independent annotation and more representative evaluation data are required.

## 4. Comparative Assessment

Qwen alone achieved the strongest observed balance of recall, false positive rate and automatic classification workload on this dataset.

The OR strategy introduced additional false positives without improving threat recall.

The AND strategy substantially reduced threat recall.

The Consensus strategy preserved threat interception but increased manual review workload.

## 5. Proposed Corrective Actions

- Independently review ground-truth labels.
- Develop an additional representative evaluation dataset.
- Evaluate alternative classifier prompts using development data.
- Investigate contextual rule-based detection.
- Compare Qwen-only and hybrid architectures.
- Establish explicit safety and operational acceptance criteria.
- Preserve historical benchmark evidence.
- Evaluate optimized implementations on previously unseen data.

## 6. Conclusion

The evaluation demonstrates that increasing architectural complexity does not necessarily improve safety performance.

The current implementation is an experimental QA and AI safety framework, not a production-ready moderation system.

Further optimization must be supported by measurable improvements on independently reviewed evaluation data.