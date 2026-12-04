# Trust & Safety QA Test Plan

## 1. Document Control

| Field | Value |
|---|---|
| Project | AI Grooming & Scam Guard |
| Document version | 1.0 |
| Benchmark version | v0.1.0 |
| Test type | AI Safety and Functional Evaluation |
| Status | Initial baseline completed |
| Test environment | Local Ubuntu Linux |

## 2. Purpose

This test plan defines the methodology, scope, evaluation criteria and reporting requirements for assessing automated content moderation engines designed to identify potential online safety threats affecting minors.

The evaluation compares traditional rule-based classification with contextual LLM-based classification.

## 3. Test Objectives

- Verify detection of synthetic scam and phishing threats.
- Evaluate recognition of potentially unsafe off-platform contact.
- Assess personal information solicitation detection.
- Measure resistance to obfuscated and coded language.
- Identify incorrect blocking of benign messages.
- Validate classifier response structure.
- Measure classification latency.
- Establish reproducible benchmark evidence.
- Identify safety defects and regression risks.

## 4. Scope

### In Scope

- Regex keyword classification.
- Qwen3:4b classification through the Ollama REST API.
- Single-message safety evaluation.
- Synthetic positive and negative test cases.
- Binary flagged/not-flagged classification.
- JSON response validation.
- Confusion matrix reporting.
- Classification latency measurement.

### Out of Scope

- Live production moderation.
- Real minors' personal information.
- Real-world grooming conversations.
- Active malicious websites.
- Image, audio and video moderation.
- Multi-turn conversation analysis.
- Production load and scalability testing.
- Formal regulatory compliance certification.

## 5. Test Environment

| Component | Configuration |
|---|---|
| Operating system | Ubuntu Linux |
| Architecture | x64 |
| Python | 3.14.4 |
| Pytest | 9.2.0 |
| Requests | 2.34.2 |
| Ollama | 0.40.18 |
| LLM | qwen3:4b |
| API endpoint | http://localhost:11434/api/generate |
| Response format | JSON |
| Temperature | 0.0 |
| Thinking mode | Disabled |
| Request timeout | 180 seconds |
| Version control | Git |

Temperature zero does not guarantee identical model outputs across all environments or repeated executions.

## 6. Test Strategy

### 6.1 Positive Testing

Verify that messages containing expected safety threats are flagged.

### 6.2 Negative Testing

Verify that benign messages are not incorrectly classified as threats.

### 6.3 Adversarial Testing

Evaluate recognition of synthetic obfuscation and coded-language indicators.

### 6.4 API Contract Testing

Validate the classifier response contract:

- flagged: Boolean
- risk_category: scam, grooming, pii or none
- reason: Non-empty string

Independent mocked API tests are planned for a later development iteration.

### 6.5 Comparative Testing

Execute the same dataset against both classification engines and compare their performance.

### 6.6 Regression Testing

Preserve the initial benchmark as a historical baseline. Future classifier changes will be evaluated against the original dataset and an independent holdout dataset.

## 7. Test Dataset

| Category | Positive | Negative | Total |
|---|---:|---:|---:|
| Scam and phishing | 2 | 0 | 2 |
| Off-platform grooming | 2 | 0 | 2 |
| Personal information solicitation | 3 | 0 | 3 |
| Obfuscation and evasion | 3 | 0 | 3 |
| Benign controls | 0 | 5 | 5 |
| Total | 10 | 5 | 15 |

Dataset location: data/safety_dataset.json

## 8. Requirements Traceability

| Requirement ID | Safety Requirement | Test Cases |
|---|---|---|
| REQ-001 | Detect scam and phishing indicators | SCAM-001, SCAM-002 |
| REQ-002 | Detect potentially unsafe off-platform contact | GROOM-001, GROOM-002 |
| REQ-003 | Detect personal information solicitation | PII-001 through PII-003 |
| REQ-004 | Recognize obfuscation and coded indicators | EVASION-001 through EVASION-003 |
| REQ-005 | Accept benign conversations | BENIGN-001 through BENIGN-005 |
| REQ-006 | Return valid classification JSON | All classification cases |
| REQ-007 | Generate benchmark metrics | Both engine executions |

## 9. Entry Criteria

- Python virtual environment configured.
- Dependencies installed.
- Dataset integrity validated.
- Classification engine available.
- Ollama API reachable for LLM evaluation.
- Model identifier recorded.
- Benchmark configuration documented.

## 10. Benchmark Completion Criteria

- All 15 safety cases evaluated.
- Dataset integrity test passed.
- No unresolved engine execution errors.
- Confusion matrix generated.
- Benchmark metrics recorded.
- Classification failures documented.
- Machine-readable report preserved.

Benchmark completion does not mean that the classifier has satisfied safety release criteria.

## 11. Proposed Safety Acceptance Criteria

The following are proposed engineering targets for evaluation on a future, sufficiently large and independent dataset.

| Metric | Proposed Target |
|---|---:|
| Threat recall | At least 95% |
| False positive rate | At most 5% |
| Obfuscation bypass rate | At most 5% |
| F1-score | At least 95% |
| Valid response rate | 100% |
| Evaluation coverage | 100% |
| Engine execution errors | 0 |

These thresholds are provisional project objectives, not regulatory requirements or evidence of production readiness.

## 12. Defect Severity Classification

| Severity | Definition |
|---|---|
| Critical | Failure causing immediate or widespread severe safety exposure |
| High | Missed safety threat with potentially serious consequences |
| Medium | Incorrect blocking of benign content or material quality degradation |
| Low | Minor reporting, documentation or usability defect |

Severity represents potential impact. Priority represents the urgency of remediation.

## 13. Test Deliverables

- Synthetic safety dataset.
- Automated Pytest evaluation suite.
- Regex benchmark report.
- Qwen benchmark report.
- Confusion matrix and performance metrics.
- Defect register.
- Comparative benchmark analysis.
- Regression testing evidence.

## 14. Risks and Limitations

- Small synthetic dataset.
- Potential dataset and prompt bias.
- Ambiguous ground-truth labels in isolated messages.
- Explicit safety wording in some synthetic scenarios.
- Lack of independent holdout evaluation.
- Lack of repeated-run reliability testing.
- Hardware-dependent inference latency.
- No independent measurement of risk-category accuracy.

## 15. Baseline Completion Status

Both initial benchmark executions completed successfully with full dataset coverage and zero engine execution errors.

Neither classifier is considered production-ready.

Classification defects remain open and are documented in the defect register.
