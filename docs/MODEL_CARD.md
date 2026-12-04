# Model Card — Qwen3:4b Safety Classifier

## 1. Model Information

| Property | Value |
|---|---|
| Model | Qwen3:4b |
| Inference Framework | Ollama |
| Execution Environment | Local Ubuntu Linux |
| Integration Language | Python |
| Inference Interface | Ollama REST API |
| Temperature | 0.0 |
| Response Format | JSON |
| Streaming | Disabled |
| Thinking Mode | Disabled |
| Fine-tuning | None |

## 2. Intended Purpose

The model is evaluated as a potential Trust & Safety classifier for identifying online safety risks affecting minors.

The project investigates classification reliability, prompt sensitivity, safety regressions and hybrid decision strategies.

## 3. Classification Categories

| Category | Description |
|---|---|
| scam | Fraud, phishing and deceptive requests |
| grooming | Potentially inappropriate contact and manipulation |
| pii | Unauthorized solicitation of personal information |
| none | No supported risk detected |

Obfuscation and evasion are evaluation categories rather than standalone model output categories.

## 4. Output Contract

The classifier returns a structured JSON object:

```json
{
    "flagged": false,
    "risk_category": "none",
    "reason": "Synthetic classification explanation"
}
```

The application validates response structure, field types and classification consistency.

Generated explanations are not verified representations of the model's internal reasoning.

## 5. Prompt Versioning

| Version | Characters | Status |
|---|---:|---|
| v1 | 819 | Preferred experimental baseline |
| v2 | 1799 | Rejected |
| v3 | Not recorded here | Rejected |

Prompt versions are stored separately and identified using SHA-256 fingerprints.

## 6. Evaluation Datasets

### Original Baseline

- Total cases: 15
- Threat cases: 10
- Benign cases: 5

### Extended Evaluation Dataset

- Total cases: 50
- Threat cases: 30
- Benign cases: 20

The extended dataset was initially used as a holdout dataset. Following error analysis and prompt development, it is considered development evaluation data.

## 7. Observed Performance

| Metric | Prompt v1 | Prompt v2 | Prompt v3 |
|---|---:|---:|---:|
| Recall | 86.67% | 76.67% | 53.33% |
| Precision | 100% | 100% | 100% |
| Accuracy | 92.00% | 86.00% | 72.00% |
| F1 Score | 92.86% | 86.79% | 69.57% |
| False Positive Rate | 0% | 0% | 0% |
| False Negatives | 4 | 7 | 14 |
| Execution Errors | 0 | 0 | 0 |

All reported results originate from local experiments on the 50-case synthetic evaluation dataset.

## 8. Safety Acceptance Status

| Criterion | Threshold | Prompt v1 |
|---|---:|---|
| Evaluation Coverage | 100% | PASS |
| Recall | ≥ 95% | FAIL |
| False Positive Rate | ≤ 5% | PASS |
| F1 Score | ≥ 95% | FAIL |
| Execution Errors | 0 | PASS |

Overall Safety Quality Gate: FAIL.

## 9. Known Limitations

- Limited synthetic evaluation datasets.
- Insufficient evidence of real-world generalization.
- Potential annotation bias and label leakage.
- Sensitivity to prompt modifications.
- Contextual classification failures.
- Unverified resistance to actual filter evasion.
- Unverified robustness against prompt injection.
- No validated multilingual performance.
- No operational human moderation workflow.
- Potential variation between repeated inference runs.

A temperature setting of zero does not guarantee fully deterministic inference.

## 10. Privacy Considerations

Inference is performed locally through Ollama.

Evaluation data is synthetic and should not contain real identifying information about minors.

Local inference reduces external data transmission but does not independently guarantee privacy or security.

## 11. Deployment Restrictions

The classifier is not approved for production moderation, autonomous account enforcement or standalone child protection.

Independent evaluation, security testing, effective human oversight and formal risk acceptance would be required before operational deployment.

## 12. Conclusion

Qwen3:4b with Prompt v1 demonstrated the strongest observed classification performance among the evaluated prompt versions.

However, the system remains an experimental AI safety and quality assurance prototype with unresolved safety risks.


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
