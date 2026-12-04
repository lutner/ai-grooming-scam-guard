# AI Risk Assessment

## 1. Assessment Scope

This assessment identifies technical, operational, privacy and AI safety risks associated with the experimental AI Grooming & Scam Guard framework.

## 2. Risk Assessment Methodology

Likelihood and impact are evaluated using a qualitative scale.

| Score | Likelihood | Impact |
|---:|---|---|
| 1 | Very unlikely | Negligible |
| 2 | Unlikely | Minor |
| 3 | Possible | Moderate |
| 4 | Likely | Major |
| 5 | Very likely | Severe |

Risk Score = Likelihood × Impact

| Score | Risk Level |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

## 3. Risk Register

| ID | Risk | Likelihood | Impact | Score | Level |
|---|---|---:|---:|---:|---|
| RISK-001 | Missed harmful content | 4 | 5 | 20 | Critical |
| RISK-002 | Incorrect flagging of benign content | 3 | 4 | 12 | High |
| RISK-003 | Obfuscation and filter evasion | 4 | 5 | 20 | Critical |
| RISK-004 | AI prompt regression | 4 | 5 | 20 | Critical |
| RISK-005 | Insufficient dataset representativeness | 5 | 4 | 20 | Critical |
| RISK-006 | Model execution failure | 3 | 4 | 12 | High |
| RISK-007 | Excessive human review workload | 4 | 4 | 16 | High |
| RISK-008 | Excessive inference latency | 4 | 3 | 12 | High |
| RISK-009 | Unauthorized personal data exposure | 2 | 5 | 10 | High |
| RISK-010 | Overreliance on automated decisions | 4 | 5 | 20 | Critical |
| RISK-011 | Prompt injection | 3 | 5 | 15 | High |
| RISK-012 | Benchmark integrity compromise | 3 | 4 | 12 | High |

## 4. Risk Mitigation Register

| Risk ID | Mitigation | Status |
|---|---|---|
| RISK-001 | Recall thresholds and independent evaluation | Partial |
| RISK-002 | False positive monitoring and contextual evaluation | Partial |
| RISK-003 | Dedicated evasion testing | Partial |
| RISK-004 | Prompt versioning, A/B testing and quality gates | Implemented |
| RISK-005 | Representative datasets and independent annotation | Planned |
| RISK-006 | Response validation and exception handling | Implemented |
| RISK-007 | Review-rate measurement and strategy evaluation | Partial |
| RISK-008 | Latency measurement and performance evaluation | Partial |
| RISK-009 | Local inference and synthetic datasets | Partial |
| RISK-010 | Usage restrictions and proposed human oversight | Partial |
| RISK-011 | Untrusted-input instructions and dedicated security testing | Partial |
| RISK-012 | Dataset checksums and reproducibility metadata | Partial |

Implemented controls do not establish that the associated risk has been eliminated.

## 5. Observed Experimental Failures

### False Negatives

The best-performing prompt missed four of thirty labeled threat cases.

### Prompt Regression

Prompt v2 reduced recall from 86.67% to 76.67%.

Prompt v3 reduced recall to 53.33%.

Both experimental versions were rejected.

### Human Review Workload

The Hybrid Consensus strategy routed 62% of the 50-case evaluation dataset to proposed manual review.

### Dataset Limitations

The evaluation dataset contains synthetic risk descriptions rather than representative user conversations.

The results cannot establish real-world detection accuracy or resistance to actual filter evasion.

## 6. Risk Acceptance

Critical safety risks remain unresolved.

The framework is suitable for controlled local research, educational demonstrations and software quality assurance experiments.

It is not approved for production deployment or autonomous moderation involving minors.

## 7. Residual Risk

Residual risk must be reassessed following:

- Independent dataset evaluation.
- Model or prompt changes.
- Classification strategy changes.
- Security testing.
- Human moderation workflow validation.
- Changes to the intended operational environment.

## 8. Assessment Limitations

Risk scores represent preliminary qualitative engineering judgments rather than statistically measured probabilities.

No independent risk assessment or formal safety certification has been performed.

## 9. Final Assessment

Software quality controls are implemented and extensively tested.

However, unresolved classification failures and dataset limitations prevent a positive production safety assessment.

**Overall status: Experimental — Not production-ready.**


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
