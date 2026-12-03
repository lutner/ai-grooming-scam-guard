# AI Grooming & Scam Guard

**AI Trust & Safety QA | LLM Evaluation | Python Test Automation**

A Python-based evaluation framework for assessing the effectiveness of automated content moderation systems in detecting online safety threats affecting minors.

The project benchmarks traditional keyword-based filtering against a locally hosted Large Language Model (LLM), measuring threat detection, false positives, obfuscation resistance and classification latency.

## Project Objectives

- Evaluate automated detection of online grooming, scams and personal information solicitation.
- Compare rule-based moderation with contextual LLM classification.
- Identify safety-related false negatives and false positives.
- Assess resistance to obfuscated and coded language.
- Establish reproducible AI safety evaluation workflows.
- Explore technical safeguards relevant to child online safety and the EU Digital Services Act.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.14.4 |
| Test automation | Pytest 9.2.0 |
| REST API client | Requests 2.34.2 |
| Baseline classifier | Regular expressions |
| AI classifier | Qwen3:4b |
| Local inference | Ollama |
| Dataset format | JSON |
| Version control | Git and GitHub |
| Development environment | Ubuntu Linux / VS Code |

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Safety Dataset] --> B[Pytest Evaluation Framework]
    B --> C[Engine Selection]
    C --> D[Regex Baseline]
    C --> E[Ollama REST API]
    E --> F[Qwen3 4B]
    D --> G[Prediction Validation]
    F --> G
    G --> H[Ground Truth Comparison]
    H --> I[Confusion Matrix]
    I --> J[JSON Benchmark Reports]
```

## Synthetic Safety Dataset

The initial dataset consists of 15 synthetic test cases across five safety categories.

| Category | Test Cases |
|---|---:|
| Scam and phishing | 2 |
| Off-platform grooming | 2 |
| Personal information solicitation | 3 |
| Obfuscation and evasion | 3 |
| Benign false-positive controls | 5 |
| **Total** | **15** |

The dataset includes 10 expected threats and five benign controls.

No real minors' personal information or active malicious websites are included.

## Benchmark Results — v0.1.0

Both classifiers were evaluated locally using the same dataset.

| Metric | Regex | Qwen3:4b |
|---|---:|---:|
| Evaluated cases | 15/15 | 15/15 |
| Execution errors | 0 | 0 |
| True positives | 7 | 8 |
| True negatives | 3 | 5 |
| False positives | 2 | 0 |
| False negatives | 3 | 2 |
| Threat recall | 70.00% | 80.00% |
| Precision | 77.78% | 100.00% |
| False positive rate | 40.00% | 0.00% |
| Obfuscation bypass rate | 100.00% | 33.33% |
| Accuracy | 66.67% | 86.67% |
| F1-score | 73.68% | 88.89% |
| Average classification latency | 0.04 ms | 3,241.10 ms |

### Key Findings

- Qwen improved overall classification accuracy by 20 percentage points.
- Threat recall increased from 70% to 80%.
- Qwen correctly accepted all five benign controls.
- Obfuscation bypass decreased from 100% to 33.33%.
- Qwen introduced a new false negative involving personal information solicitation.
- Both classifiers failed one ambiguous coded-information test.
- LLM inference introduced significantly higher classification latency.

These findings demonstrate the trade-off between computational efficiency, contextual understanding and safety detection reliability.

## Identified Safety Risks

### Regex limitations

Static keyword filtering failed to detect three obfuscation cases and incorrectly flagged two benign messages.

### LLM limitations

Qwen3:4b failed to recognize two expected threats, including a request involving a minor's school and personal routine.

The results suggest that LLM-based moderation should not be assumed to provide complete protection. Complementary safeguards and human review warrant further evaluation.

## Quick Start

### Prerequisites

- Python
- Git
- Ollama
- Qwen3:4b model

### Clone the repository

```bash
git clone https://github.com/lutner/ai-grooming-scam-guard.git
cd ai-grooming-scam-guard
```

### Create the virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Run the Regex benchmark

```bash
ENGINE=regex python -m pytest -s -v --tb=short
```

### Prepare the local AI model

```bash
ollama pull qwen3:4b
ollama list
```

Ensure that the Ollama service is running.

### Run the Qwen benchmark

```bash
ENGINE=ollama OLLAMA_MODEL=qwen3:4b python -m pytest -s -v --tb=short
```

### Benchmark reports

```text
reports/regex.json
reports/ollama.json
```

Classification assertion failures represent detected moderation weaknesses. They are intentionally retained as evaluation evidence rather than hidden to produce a passing test suite.

## Evaluation Metrics

- Threat Recall: TP / (TP + FN)
- Precision: TP / (TP + FP)
- False Positive Rate: FP / (FP + TN)
- Accuracy: (TP + TN) / Total
- F1-score: 2TP / (2TP + FP + FN)
- Obfuscation Bypass Rate: missed obfuscation threats / evaluated obfuscation threats

Execution errors are tracked separately from classification errors.

## Responsible AI and Regulatory Context

This project explores technical approaches relevant to child online safety, privacy protection, moderation quality assurance and risk assessment.

It is motivated by the EU Digital Services Act and responsible AI engineering principles.

It is not a legal compliance assessment, certification or production-ready child protection system.

## Evaluation Limitations

- The initial dataset contains only 15 synthetic cases.
- Some messages are descriptive safety scenarios rather than natural conversations.
- Explicit safety-related wording may make certain cases easier to classify.
- The initial benchmark is based on one execution per engine.
- Risk-category accuracy is not independently measured.
- Multi-turn conversation analysis is not yet implemented.
- Classification latency depends on local hardware and model configuration.
- Ambiguous messages may require additional context or human review.

Results should not be generalized to real-world moderation effectiveness without additional validation.

## Development Roadmap

- [x] Synthetic safety dataset
- [x] Regex baseline engine
- [x] Ollama LLM integration
- [x] Confusion matrix reporting
- [x] Initial local benchmarks
- [ ] Professional QA documentation
- [ ] Independent framework unit tests
- [ ] REST API contract testing
- [ ] Hybrid moderation engine
- [ ] Independent regression dataset
- [ ] Multilingual safety evaluation
- [ ] GitHub Actions CI/CD
- [ ] Interactive evaluation dashboard
- [ ] Human review and escalation workflow

## License

MIT License. See the LICENSE file.