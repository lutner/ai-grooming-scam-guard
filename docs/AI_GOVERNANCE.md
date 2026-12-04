# AI Governance Framework

## 1. Purpose

AI Grooming & Scam Guard is an experimental Trust & Safety evaluation framework designed to investigate automated detection of potential online safety risks affecting minors.

The project focuses on AI quality assurance, safety evaluation, regression testing, reproducibility, and risk assessment.

## 2. Intended Use

- AI safety research and experimentation.
- Automated software quality assurance.
- Classification performance evaluation.
- Prompt engineering and regression testing.
- Trust & Safety workflow demonstrations.
- Educational and professional portfolio development.

## 3. Prohibited Use

The system must not be used as:

- A standalone child protection mechanism.
- A production moderation system without further validation.
- A replacement for trained human moderators.
- An autonomous decision-making system for account suspension.
- A guarantee of safe online communication.

## 4. Governance Principles

| Principle | Implementation |
|---|---|
| Accountability | Documented evaluation results and acceptance criteria |
| Transparency | Accessible benchmark reports and classification explanations |
| Safety | Experimental safety quality gates |
| Privacy | Local inference and synthetic evaluation data |
| Reproducibility | Versioned prompts, checksums and benchmark metadata |
| Reliability | Automated unit, contract, integration and UI tests |
| Human Oversight | Experimental review-routing strategy |

## 5. AI System Inventory

| Component | Purpose |
|---|---|
| Regex Engine | Rule-based risk classification |
| Qwen3:4b | AI-based contextual classification |
| Ollama | Local model inference |
| Hybrid Engine | Combined classification strategies |
| Prompt Manager | Version-controlled AI instructions |
| Benchmark Framework | Performance evaluation |
| Quality Gate | Automated acceptance criteria |
| Streamlit Dashboard | Evaluation results and risk visualization |
| GitHub Actions | Automated software quality validation |

## 6. Human Oversight

The Consensus strategy supports three decision states:

- ALLOW: No risk detected by either classifier.
- REVIEW: Classifiers disagree or an execution error occurs.
- FLAG: Both classifiers identify a potential risk.

An ALLOW decision does not establish that a message is safe.

The REVIEW decision represents a proposed moderation workflow. An operational human review process has not been implemented.

## 7. AI Change Management

Changes to prompts, models, classifiers, datasets or safety thresholds should follow a controlled evaluation process:

1. Document the proposed change.
2. Preserve the existing baseline.
3. Execute automated software tests.
4. Perform comparative AI evaluation.
5. Investigate performance regressions.
6. Apply safety quality gates.
7. Document the acceptance or rejection decision.
8. Validate accepted changes using previously unseen evaluation data.

## 8. Current Safety Status

The best-performing evaluated prompt achieved:

| Metric | Observed Result |
|---|---:|
| Recall | 86.67% |
| Precision | 100% |
| False Positive Rate | 0% |
| Accuracy | 92% |
| F1 Score | 92.86% |
| False Negatives | 4 |
| Execution Errors | 0 |

These results were obtained using a synthetic dataset containing 50 cases.

The current classifier does not satisfy all experimental safety acceptance criteria.

**AI Safety Quality Gate: FAIL**

## 9. Data Governance

- Use synthetic evaluation data.
- Avoid collecting real personal information.
- Do not include identifiable information about minors.
- Preserve historical evaluation datasets.
- Maintain dataset integrity through SHA-256 checksums.
- Record dataset limitations and potential annotation bias.
- Separate development datasets from independent evaluation datasets.

## 10. Monitoring and Incident Management

Identified failures should be recorded with:

- Unique defect identifier.
- Description and affected component.
- Severity and potential impact.
- Reproduction steps.
- Supporting evaluation evidence.
- Proposed corrective action.
- Regression testing results.

## 11. Regulatory Position

The framework is designed around general principles of responsible AI development, safety evaluation and accountable engineering.

It has not undergone formal regulatory assessment, independent certification or legal compliance auditing.

No regulatory compliance or production safety claims are made.

## 12. Governance Conclusion

AI Grooming & Scam Guard is a research and quality assurance prototype.

Successful software testing does not guarantee AI safety.

Deployment in environments involving minors would require substantially more representative evaluation data, independent validation, effective human oversight, security assessment and appropriate organizational approval.


## Final Evaluation Update — 2026-12-04

A subsequent evaluation on 60 previously unseen
synthetic cases produced the following results
for the preferred Prompt v1:

- Recall: 40.00%
- Precision: 100.00%
- Accuracy: 70.00%
- F1 Score: 57.14%
- False Negative Rate: 60.00%
- False Positive Rate: 0.00%
- False Negatives: 18 of 30 threat cases
- Execution Errors: 0

Earlier performance figures in this document
represent historical development experiments.

The latest evaluation supersedes earlier results
for the final safety acceptance decision.

AI Safety Quality Gate: FAIL.

Production Deployment Decision: NO-GO.

See [Final Evaluation Report](FINAL_EVALUATION_REPORT.md)
for detailed results and limitations.
