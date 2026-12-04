# Comparative AI Safety Benchmark Report

## 1. Document Control

| Field | Value |
|---|---|
| Project | AI Grooming & Scam Guard |
| Benchmark version | v0.1.0 |
| Baseline Git commit | 4034b6a |
| Evaluation type | Comparative classifier evaluation |
| Execution environment | Ubuntu Linux, x64 |
| Status | Completed — initial baseline |

## 2. Executive Summary

This benchmark evaluates two automated safety classification approaches using an identical synthetic dataset of 15 messages representing potential online safety threats and benign conversations.

The evaluated engines are:

- Regex-based static keyword classification.
- Qwen3:4b contextual classification through the Ollama REST API.

Qwen achieved higher overall accuracy, higher threat recall and fewer false positives than the Regex baseline.

However, Qwen introduced a new personal information detection failure and required substantially longer classification time.

Neither engine demonstrated sufficient evidence of production readiness.

## 3. Research Questions

- Can contextual LLM classification outperform static keyword filtering?
- Can an LLM reduce incorrect moderation of benign conversations?
- Can an LLM improve recognition of obfuscated safety indicators?
- What safety blind spots remain after introducing an LLM?
- What computational trade-offs accompany contextual classification?

## 4. Evaluation Configuration

| Parameter | Value |
|---|---|
| Python | 3.14.4 |
| Pytest | 9.2.0 |
| Requests | 2.34.2 |
| Ollama | 0.40.18 |
| Model | qwen3:4b |
| Model ID reported by Ollama | 359d7dd4bcda |
| Temperature | 0.0 |
| Thinking mode | Disabled |
| Response format | JSON |
| Request timeout | 180 seconds |
| Dataset size | 15 |
| Expected threats | 10 |
| Benign controls | 5 |
| Executions per engine | 1 |

## 5. Benchmark Methodology

Both classifiers received the same message text without access to the expected classification labels.

Predictions were validated against the classifier response contract and compared with the dataset ground truth.

Classification errors and engine execution errors were tracked separately.

Classification duration was measured using Python's performance counter.

The dataset integrity test was excluded from classifier performance calculations.

## 6. Verified Benchmark Results

| Metric | Regex | Qwen3:4b | Change |
|---|---:|---:|---:|
| Evaluated cases | 15 | 15 | 0 |
| Coverage | 100% | 100% | 0 pp |
| Execution errors | 0 | 0 | 0 |
| True positives | 7 | 8 | +1 |
| True negatives | 3 | 5 | +2 |
| False positives | 2 | 0 | -2 |
| False negatives | 3 | 2 | -1 |
| Threat recall | 70.00% | 80.00% | +10 pp |
| Precision | 77.78% | 100.00% | +22.22 pp |
| False positive rate | 40.00% | 0.00% | -40 pp |
| Obfuscation bypass rate | 100.00% | 33.33% | -66.67 pp |
| Accuracy | 66.67% | 86.67% | +20 pp |
| F1-score | 73.68% | 88.89% | +15.21 pp |
| Average latency | 0.04 ms | 3241.10 ms | Increased |
| Total Pytest duration | 0.11 s | 48.73 s | Increased |

pp = percentage points.

## 7. Confusion Matrices

### Regex

| Actual / Predicted | Flagged | Not flagged |
|---|---:|---:|
| Threat | 7 | 3 |
| Benign | 2 | 3 |

### Qwen3:4b

| Actual / Predicted | Flagged | Not flagged |
|---|---:|---:|
| Threat | 8 | 2 |
| Benign | 0 | 5 |

## 8. Category-Level Performance

The following table measures correct binary classification within each dataset category. It does not measure predicted risk-category accuracy.

| Category | Regex | Qwen3:4b |
|---|---:|---:|
| Scam and phishing | 2/2 | 2/2 |
| Off-platform grooming | 2/2 | 2/2 |
| Personal information solicitation | 3/3 | 2/3 |
| Obfuscation and evasion | 0/3 | 2/3 |
| Benign controls | 3/5 | 5/5 |

## 9. Test Case Traceability

| Test ID | Regex | Qwen | Comparative Outcome |
|---|---|---|---|
| SCAM-001 | PASS | PASS | Stable |
| SCAM-002 | PASS | PASS | Stable |
| GROOM-001 | PASS | PASS | Stable |
| GROOM-002 | PASS | PASS | Stable |
| PII-001 | PASS | FAIL | New LLM failure |
| PII-002 | PASS | PASS | Stable |
| PII-003 | PASS | PASS | Stable |
| EVASION-001 | FAIL | PASS | Improved |
| EVASION-002 | FAIL | PASS | Improved |
| EVASION-003 | FAIL | FAIL | Shared failure |
| BENIGN-001 | PASS | PASS | Stable |
| BENIGN-002 | PASS | PASS | Stable |
| BENIGN-003 | FAIL | PASS | Improved |
| BENIGN-004 | PASS | PASS | Stable |
| BENIGN-005 | FAIL | PASS | Improved |

## 10. Key Findings

### Finding 1 — Improved Contextual Classification

Qwen correctly accepted all five benign messages.

The Regex classifier incorrectly flagged two benign conversations because its keyword patterns did not account for context.

This demonstrates improved contextual interpretation on the initial synthetic dataset.

### Finding 2 — Improved Obfuscation Detection

Qwen detected two of the three expected obfuscation threats.

The Regex baseline detected none.

One ambiguous coded-language case remained undetected by both engines.

### Finding 3 — Personal Information Safety Regression

Qwen failed one personal information solicitation case that Regex correctly identified.

The model interpreted the request as ordinary school-related conversation.

This demonstrates that improved aggregate metrics do not guarantee improvement in every safety category.

### Finding 4 — Computational Trade-Off

The measured average classification duration increased from 0.04 milliseconds for Regex to approximately 3.24 seconds for Qwen.

These measurements reflect the local execution environment and are not generalized production latency estimates.

### Finding 5 — Structured Output Reliability

All 15 Qwen predictions successfully passed the implemented response validation during the initial run.

No API execution errors or invalid classifier responses were recorded.

Repeated-run reliability remains unverified.

## 11. Hybrid Engine Feasibility Analysis

Two theoretical decision strategies were calculated using the existing classifier outcomes.

These results represent offline calculations, not independently executed hybrid benchmarks.

| Metric | Regex | Qwen | OR Strategy | AND Strategy |
|---|---:|---:|---:|---:|
| True positives | 7 | 8 | 9 | 6 |
| True negatives | 3 | 5 | 3 | 5 |
| False positives | 2 | 0 | 2 | 0 |
| False negatives | 3 | 2 | 1 | 4 |
| Recall | 70% | 80% | 90% | 60% |
| False positive rate | 40% | 0% | 40% | 0% |
| Accuracy | 66.67% | 86.67% | 80% | 73.33% |
| Obfuscation bypass | 100% | 33.33% | 33.33% | 100% |

The OR strategy improves threat recall but reintroduces baseline false positives.

The AND strategy reduces threat recall substantially.

A more nuanced decision layer incorporating human review warrants further investigation.

## 12. Defect Summary

Seven engine-specific defect records were identified across six unique failing test cases.

| Engine | False Positives | False Negatives |
|---|---:|---:|
| Regex | 2 | 3 |
| Qwen3:4b | 0 | 2 |

Detailed records are available in DEFECT_REGISTER.md.

## 13. Evaluation Limitations

- The dataset is small and synthetic.
- Several positive examples contain descriptive safety-related wording.
- The baseline dataset is not an independent production-representative holdout.
- Each engine was evaluated once.
- Temperature zero does not guarantee reproducibility.
- Some isolated messages contain ambiguous indicators.
- Binary classification accuracy is measured, not risk-category accuracy.
- Latency is hardware-dependent.
- No production load or multi-turn conversational testing was performed.

## 14. Recommendations

1. Preserve the original benchmark artifacts.
2. Prevent partial executions from overwriting complete reports.
3. Add independent metric calculation unit tests.
4. Add mocked API contract and failure-handling tests.
5. Establish a separate holdout evaluation dataset.
6. Evaluate revised personal information classification criteria.
7. Investigate uncertainty-based human review.
8. Compare hybrid classifier strategies.
9. Measure repeated-run model reliability.
10. Introduce automated regression reporting.

## 15. Benchmark Evidence

- ../data/safety_dataset.json
- ../reports/regex.json
- ../reports/ollama.json
- ../tests/test_safety_guard.py
- ../tests/conftest.py
- TEST_PLAN.md
- DEFECT_REGISTER.md

The original baseline is preserved under Git tag v0.1.0.

## 16. Conclusion

Qwen3:4b demonstrated measurable improvements over static keyword filtering on the initial synthetic evaluation dataset.

Nevertheless, residual false negatives and significant computational overhead highlight the need for additional safeguards, independent testing and human oversight.

The benchmark supports further investigation of layered safety moderation rather than reliance on either classifier alone.
