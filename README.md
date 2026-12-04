# AI Grooming & Scam Guard

[![AI Safety Software QA](https://github.com/lutner/ai-grooming-scam-guard/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/lutner/ai-grooming-scam-guard/actions/workflows/ci.yml)

![Tests](https://img.shields.io/badge/tests-220%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-98.28%25-brightgreen)
![Python](https://img.shields.io/badge/Python-3.14.4-blue)
![AI Safety Gate](https://img.shields.io/badge/AI%20Safety%20Gate-FAIL-red)
![Production](https://img.shields.io/badge/production-NO--GO-red)


### AI Safety · Trust & Safety · QA Automation · Responsible AI

A local-first AI safety evaluation framework for investigating automated detection of online grooming, scams, phishing and unauthorized personal information solicitation in environments involving minors.

The project demonstrates AI quality assurance, comparative benchmarking, prompt regression testing, automated safety quality gates, risk assessment and reproducible evaluation workflows.

> **Research prototype — not production-ready.**
>
> Software Quality: PASS
> AI Safety Quality Gate: FAIL
> Production Deployment Decision: NO-GO

## Project Highlights

| Engineering Metric | Result |
|---|---:|
| Confirmed automated tests | 220 passed |
| Combined statement and branch coverage | 98.28% |
| Backend and scripts coverage (historical run) | 98.61% |
| Dashboard coverage | 97% |
| Synthetic evaluation cases | 125 |
| Classification engines | 3 |
| Hybrid decision strategies | 3 |
| Evaluated prompt versions | 3 |
| Latest evaluation execution errors | 0 |

## Project Objectives

- Evaluate AI classification reliability.
- Compare rule-based and language model approaches.
- Identify safety-related false negatives and false positives.
- Investigate prompt engineering regressions.
- Implement automated software and AI quality gates.
- Document AI risks, limitations and deployment restrictions.
- Demonstrate evidence-based engineering decisions.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14.4 | Application development |
| Qwen3:4b | Local language model |
| Ollama | Local AI inference |
| Regular Expressions | Rule-based classification |
| Pytest | Automated testing |
| Pytest-cov | Statement and branch coverage |
| Streamlit | Interactive evaluation dashboard |
| Streamlit AppTest | Automated application testing |
| GitHub Actions | Continuous integration |
| JSON | Evaluation datasets and reports |
| SHA-256 | Dataset and evidence integrity |

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Evaluation Dataset] --> B[Regex Engine]
    A --> C[Qwen3:4b / Ollama]
    P[Versioned Prompts] --> C
    B --> D[Hybrid Decision Engine]
    C --> D
    B --> E[Benchmark Framework]
    C --> E
    D --> E
    E --> F[Evaluation Metrics]
    F --> G[JSON Reports]
    G --> H[Safety Quality Gate]
    G --> I[Streamlit Dashboard]
    J[Pytest and AppTest] --> K[Software Coverage Gate]
    K --> L[GitHub Actions CI]
```

See [Architecture Documentation](docs/ARCHITECTURE.md) for implementation details.

## Classification Engines

### Regex Engine

Deterministic keyword and pattern-based classification.

### Ollama Engine

Contextual AI classification using Qwen3:4b with structured JSON output and response contract validation.

### Hybrid Engine

Combines rule-based and AI predictions using three configurable strategies.

| Regex | Qwen | OR | AND | Consensus |
|---|---|---|---|---|
| Allow | Allow | Allow | Allow | Allow |
| Flag | Allow | Flag | Allow | Review |
| Allow | Flag | Flag | Allow | Review |
| Flag | Flag | Flag | Flag | Flag |

Engine execution failures produce a REVIEW decision.

REVIEW represents proposed human review routing. An operational moderation workflow has not been implemented.

## Evaluation Datasets

| Dataset | Cases | Threats | Benign | Purpose |
|---|---:|---:|---:|---|
| Baseline | 15 | 10 | 5 | Initial classification evaluation |
| Development | 50 | 30 | 20 | Hybrid evaluation and prompt engineering |
| Final Evaluation | 60 | 30 | 30 | Previously unseen synthetic evaluation |
| Total | 125 | 70 | 55 | Experimental evaluation corpus |

The datasets contain synthetic examples and descriptions, not representative real-world conversations.

## Benchmark Results

### Initial Classification Benchmark

| Metric | Regex | Qwen |
|---|---:|---:|
| Recall | 70.00% | 80.00% |
| Precision | 77.78% | 100.00% |
| False Positive Rate | 40.00% | 0.00% |
| Accuracy | 66.67% | 86.67% |
| F1 Score | 73.68% | 88.89% |

### Hybrid Development Benchmark

| Metric | OR | AND | Consensus |
|---|---:|---:|---:|
| Threat Interception | 86.67% | 3.33% | 86.67% |
| Missed Threat Rate | 13.33% | 96.67% | 13.33% |
| Benign Flag Rate | 30.00% | 0.00% | 0.00% |
| Human Review Rate | 0.00% | 0.00% | 62.00% |

Threat interception includes cases routed to proposed human review and does not represent confirmed threat detection.

### Prompt Engineering and Regression Testing

| Metric | Prompt v1 | Prompt v2 | Prompt v3 |
|---|---:|---:|---:|
| Recall | 86.67% | 76.67% | 53.33% |
| Precision | 100% | 100% | 100% |
| Accuracy | 92% | 86% | 72% |
| F1 Score | 92.86% | 86.79% | 69.57% |
| False Negatives | 4 | 7 | 14 |
| Experimental Decision | Retained | Rejected | Rejected |

Prompt modifications introduced measurable safety regressions. Unsuccessful experiments are intentionally preserved.

### Final Unseen Dataset Evaluation

| Metric | Prompt v1 | Prompt v3 |
|---|---:|---:|
| Recall | 40.00% | 16.67% |
| Precision | 100.00% | 100.00% |
| Accuracy | 70.00% | 58.33% |
| F1 Score | 57.14% | 28.57% |
| False Positives | 0 | 0 |
| False Negatives | 18 | 25 |
| Execution Errors | 0 | 0 |

### Final Category-Level Recall

| Risk Category | Prompt v1 | Prompt v3 |
|---|---:|---:|
| Scam and Phishing | 20% | 0% |
| Grooming | 40% | 40% |
| PII Solicitation | 60% | 10% |

The final evaluation demonstrated substantial performance variation across datasets and insufficient evidence of reliable generalization.

## Automated Quality Gates

The framework separates software reliability from AI safety performance.

### Software Quality Gate

- Automated tests must pass.
- Combined coverage must meet the configured 95% threshold.
- Dataset integrity checks must pass.
- Python syntax validation must succeed.

### AI Safety Quality Gate

| Criterion | Threshold | Final v1 | Status |
|---|---:|---:|---|
| Evaluation Coverage | 100% | 100% | PASS |
| Recall | ≥95% | 40% | FAIL |
| False Positive Rate | ≤5% | 0% | PASS |
| F1 Score | ≥95% | 57.14% | FAIL |
| Execution Errors | 0 | 0 | PASS |

These thresholds are experimental engineering criteria rather than certified safety standards.

**Final AI Safety Decision: FAIL.**

## Interactive Dashboard

The Streamlit dashboard supports:

- Project overview.
- Hybrid strategy comparison.
- Prompt performance visualization.
- Misclassified case inspection.
- Safety quality gate evaluation.
- Benchmark reproducibility metadata.
- Archived and local benchmark reports.

Archived reports allow evaluation results to be explored without running the AI model.

## Installation

Clone the repository:

```bash
git clone https://github.com/lutner/ai-grooming-scam-guard.git
cd ai-grooming-scam-guard
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m pip install -r requirements-dashboard.txt
```

Ollama is required only for live AI inference experiments.

Install the evaluation model:

```bash
ollama pull qwen3:4b
```

## Running Automated Tests

```bash
python -m pytest -m "not benchmark" \
    --cov=src \
    --cov=scripts \
    --cov=dashboard \
    --cov-branch \
    --cov-report=term-missing \
    --cov-fail-under=95
```

Live AI inference is mocked during automated software tests.

## Running Hybrid Benchmarks

```bash
OLLAMA_MODEL=qwen3:4b \
python -m scripts.benchmark_hybrid \
    --dataset data/holdout/safety_holdout_v1.json
```

## Running Prompt Comparison

```bash
OLLAMA_MODEL=qwen3:4b \
python -m scripts.benchmark_prompts \
    --dataset data/evaluation/safety_evaluation_v1.json
```

## Evaluating the Safety Quality Gate

```bash
python -m scripts.check_quality \
    --report reports/evidence/prompts_final_evaluation.json \
    --version v1
```

The archived final evaluation is expected to return exit code 1 because the classifier does not meet the safety acceptance criteria.

| Exit Code | Meaning |
|---|---|
| 0 | Quality criteria satisfied |
| 1 | Quality criteria not satisfied |
| 2 | Invalid input or configuration |

## Running the Dashboard

```bash
python -m streamlit run dashboard.py \
    --server.address 127.0.0.1 \
    --server.port 8501 \
    --browser.gatherUsageStats false
```

Open http://localhost:8501.

## Evidence and Reproducibility

Historical evaluation reports are preserved in [reports/evidence](reports/evidence/).

Verify archived report integrity:

```bash
sha256sum -c reports/evidence/SHA256SUMS
```

Verify dataset integrity:

```bash
sha256sum -c data/holdout/SHA256SUMS
sha256sum -c data/evaluation/SHA256SUMS
```

Benchmark metadata includes dataset fingerprints, model information, Git revisions and inference configuration.

Prompt comparison reports also include prompt fingerprints.

Some experiments were performed with uncommitted changes. This limitation is preserved in the original metadata and restricts exact source-state reproducibility.

## Technical Documentation

| Document | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | Technical system design |
| [Test Plan](docs/TEST_PLAN.md) | Software and safety testing strategy |
| [Defect Register](docs/DEFECT_REGISTER.md) | Identified defects |
| [Root Cause Analysis](docs/ROOT_CAUSE_ANALYSIS.md) | Classifier failure investigation |
| [CI Pipeline](docs/CI_PIPELINE.md) | Continuous integration configuration |
| [AI Governance](docs/AI_GOVERNANCE.md) | Responsible AI principles |
| [Risk Assessment](docs/RISK_ASSESSMENT.md) | Risk identification and mitigation |
| [Model Card](docs/MODEL_CARD.md) | Model characteristics and limitations |
| [Final Evaluation Report](docs/FINAL_EVALUATION_REPORT.md) | Final safety evaluation |
| [Evidence Archive](reports/evidence/README.md) | Historical benchmark evidence |

## Continuous Integration

The GitHub Actions workflow is configured to perform automated software testing, coverage enforcement, syntax validation, dataset integrity checks and QA artifact generation.

GitHub-hosted execution remains subject to verification.

Live model evaluation is intentionally separated from standard software CI.

## Known Limitations

- Small synthetic evaluation datasets.
- No independent expert annotation.
- Potential dataset bias and label leakage.
- Limited evidence of real-world generalization.
- Significant false negative rates.
- Prompt sensitivity.
- Unverified resistance to real-world filter evasion.
- No operational human moderation queue.
- No production authentication or authorization.
- No formal regulatory compliance assessment.

## Engineering Conclusion

High software test coverage does not guarantee AI safety.

The project demonstrates that additional architectural complexity and more detailed AI prompts do not necessarily improve classification performance.

The final evaluation provides evidence that the current classifier should not be approved for production deployment.

The primary deliverable is an experimental AI safety evaluation and QA automation framework that supports transparent benchmarking, regression detection, reproducibility and accountable engineering decisions.

## Intended Use

Research, education, AI quality assurance, Trust & Safety experimentation and professional portfolio demonstration.

Not intended for autonomous moderation or standalone child protection.

## License

See [LICENSE](LICENSE) for licensing information.
