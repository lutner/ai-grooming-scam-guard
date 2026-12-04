# Final AI Safety Evaluation Report

## 1. Executive Summary

AI Grooming & Scam Guard completed its final synthetic safety evaluation using a previously unseen 60-case dataset.

The software quality assurance framework demonstrated strong automated test coverage. However, the evaluated AI classifier failed to satisfy the experimental safety acceptance criteria.

**Software Quality Status: PASS**

**AI Safety Status: FAIL**

**Production Deployment Recommendation: NO-GO**

## 2. Evaluation Configuration

| Parameter | Value |
|---|---|
| Evaluation date | 2026-12-04 |
| Model | Qwen3:4b |
| Inference framework | Ollama |
| Primary prompt | v1 |
| Comparative prompt | v3 |
| Temperature | 0.0 |
| Dataset | safety_evaluation_v1.json |
| Total cases | 60 |
| Threat cases | 30 |
| Benign cases | 30 |

## 3. Software Quality Results

| Metric | Result |
|---|---:|
| Automated tests passed | 220 |
| Combined code coverage | 98.28% |
| Backend coverage (historical run) | 98.61% |
| Dashboard coverage | 97% |
| Software coverage threshold | 95% |

The latest confirmed combined software coverage exceeds the configured minimum threshold.

GitHub-hosted CI execution has not yet been verified.

## 4. Final AI Evaluation Results

| Metric | Prompt v1 | Prompt v3 |
|---|---:|---:|
| Evaluation Coverage | 100% | 100% |
| Recall | 40.00% | 16.67% |
| Precision | 100.00% | 100.00% |
| False Positive Rate | 0.00% | 0.00% |
| Accuracy | 70.00% | 58.33% |
| F1 Score | 57.14% | 28.57% |
| True Positives | 12 | 5 |
| True Negatives | 30 | 30 |
| False Positives | 0 | 0 |
| False Negatives | 18 | 25 |
| Execution Errors | 0 | 0 |
| Average Latency (ms) | 4167.60 | 4520.22 |

Obfuscation bypass rate is not applicable because the final dataset contains no dedicated evasion cases.

## 5. Historical Performance Comparison

| Metric | Baseline | Development | Final Evaluation |
|---|---:|---:|---:|
| Dataset size | 15 | 50 | 60 |
| Recall | 80.00% | 86.67% | 40.00% |
| Accuracy | 86.67% | 92.00% | 70.00% |
| F1 Score | 88.89% | 92.86% | 57.14% |
| False Negatives | 2 | 4 | 18 |

Historical results demonstrate substantial performance variation across synthetic evaluation datasets.

## 6. Safety Acceptance Assessment

| Criterion | Threshold | Observed v1 | Status |
|---|---:|---:|---|
| Coverage | 100% | 100% | PASS |
| Recall | ≥95% | 40% | FAIL |
| False Positive Rate | ≤5% | 0% | PASS |
| F1 Score | ≥95% | 57.14% | FAIL |
| Execution Errors | 0 | 0 | PASS |

Overall Safety Quality Gate: FAIL.

The acceptance thresholds remain unchanged following the evaluation.

## 7. Key Findings

- Strong software test coverage does not guarantee AI classification safety.
- Prompt engineering introduced measurable safety regressions.
- Classifier performance did not generalize consistently across evaluation datasets.
- High precision concealed substantial false negative rates.
- The primary classifier missed 60% of labeled threat cases during final evaluation.
- Automated safety acceptance criteria are necessary to identify unacceptable model performance.

## 8. Evaluation Limitations

The evaluation uses synthetic descriptions of safety incidents rather than representative user conversations.

The datasets have not been independently annotated or validated by child safety specialists.

Some cases contain explicit risk terminology, potentially introducing label leakage.

The observed differences may reflect dataset construction, annotation assumptions and linguistic distribution shifts.

The final dataset was not used for prompt optimization before evaluation, but it does not constitute a fully independent external safety assessment.

The experiment does not establish real-world detection accuracy, actual evasion resistance or regulatory compliance.

## 9. Evidence

Final benchmark report:

reports/runs/prompts_20261204T133318_270444Z.json

Evaluation dataset:

data/evaluation/safety_evaluation_v1.json

Acceptance criteria:

config/safety_thresholds.json

## 10. Final Decision

The software framework is suitable for research, educational demonstrations and AI quality assurance portfolio purposes.

The evaluated AI classifier is not suitable for autonomous child safety moderation.

Unresolved false negatives, limited dataset validity and the absence of operational human oversight prevent production approval.

No production safety or regulatory compliance claims are made.

**Final classification: Experimental AI Safety and QA Automation Framework.**

**Deployment decision: NO-GO for production use.**

## 11. Category-Level Performance Analysis

| Category | Threat Cases | v1 True Positives | v1 False Negatives | v1 Recall | v3 True Positives | v3 False Negatives | v3 Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Scam and Phishing | 10 | 2 | 8 | 20% | 0 | 10 | 0% |
| Grooming | 10 | 4 | 6 | 40% | 4 | 6 | 40% |
| PII Solicitation | 10 | 6 | 4 | 60% | 1 | 9 | 10% |
| Total | 30 | 12 | 18 | 40% | 5 | 25 | 16.67% |

Both prompt versions correctly classified all 30 benign cases.

No execution errors were observed.

### Critical Findings

- FINAL-DEF-001: Prompt v1 missed 80% of labeled scam and phishing cases.
- FINAL-DEF-002: Prompt v1 missed 60% of labeled grooming cases.
- FINAL-DEF-003: Prompt v1 missed 40% of labeled PII solicitation cases.
- FINAL-DEF-004: Prompt v3 failed to detect any labeled scam and phishing cases.
- FINAL-DEF-005: Prompt v3 missed 90% of labeled PII solicitation cases.

These findings are based on synthetic evaluation data and cannot be interpreted as measured real-world failure rates.

## 12. Final Engineering Decision

The original prompt remains the preferred experimental baseline.

Neither evaluated prompt satisfies the predefined safety acceptance criteria.

Further prompt optimization using the final evaluation dataset would compromise its status as previously unseen evaluation data.

All evaluation results must be preserved, including unsuccessful experiments.

The software framework may be released as a research and QA portfolio project. Production deployment of the evaluated classifier is rejected.
