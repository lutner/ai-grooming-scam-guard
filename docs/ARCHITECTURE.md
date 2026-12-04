# System Architecture

## 1. Architecture Overview

AI Grooming & Scam Guard is a modular, local-first AI safety evaluation framework.

The architecture separates classification, evaluation, quality enforcement, reporting and visualization.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[Synthetic Evaluation Dataset] --> B[Regex Engine]
    A --> C[Ollama Engine]
    P[Versioned Prompts] --> C
    B --> D[Hybrid Decision Engine]
    C --> D
    B --> E[Benchmark Framework]
    C --> E
    D --> E
    E --> F[Metrics Calculation]
    F --> G[JSON Reports]
    G --> H[Safety Quality Gate]
    G --> I[Streamlit Dashboard]
    J[Safety Thresholds] --> H
    J --> I
    K[Automated Software Tests] --> L[Coverage Gate]
    L --> M[GitHub Actions CI]
```

## 3. Project Structure

```text
ai-grooming-scam-guard/
├── .github/
│   └── workflows/
│       └── ci.yml
├── config/
│   └── safety_thresholds.json
├── data/
│   ├── safety_dataset.json
│   └── holdout/
├── docs/
├── prompts/
│   ├── v1.txt
│   ├── v2.txt
│   └── v3.txt
├── reports/
│   └── runs/
├── scripts/
│   ├── benchmark_hybrid.py
│   ├── benchmark_prompts.py
│   └── check_quality.py
├── src/
│   ├── regex_engine.py
│   ├── ollama_engine.py
│   ├── hybrid_engine.py
│   ├── metrics.py
│   ├── hybrid_metrics.py
│   ├── metadata.py
│   ├── prompt_manager.py
│   └── quality_gate.py
├── tests/
├── dashboard.py
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
├── requirements-dashboard.txt
└── README.md
```

Generated reports under reports/runs are excluded from version control.

## 4. Component Responsibilities

| Component | Responsibility |
|---|---|
| regex_engine.py | Rule-based classification |
| ollama_engine.py | Local AI inference and response validation |
| hybrid_engine.py | Combined classification decisions |
| metrics.py | Binary classification metrics |
| hybrid_metrics.py | Three-state decision metrics |
| metadata.py | Reproducibility information |
| prompt_manager.py | Prompt loading and fingerprinting |
| quality_gate.py | Safety threshold evaluation |
| benchmark_hybrid.py | Hybrid strategy experiments |
| benchmark_prompts.py | Comparative prompt evaluation |
| check_quality.py | Command-line quality enforcement |
| dashboard.py | Interactive report visualization |

## 5. Hybrid Decision Logic

| Regex | Qwen | OR | AND | Consensus |
|---|---|---|---|---|
| Allow | Allow | Allow | Allow | Allow |
| Flag | Allow | Flag | Allow | Review |
| Allow | Flag | Flag | Allow | Review |
| Flag | Flag | Flag | Flag | Flag |

Engine execution errors produce a REVIEW decision regardless of the selected hybrid strategy.

REVIEW is an experimental routing decision, not a completed human moderation action.

## 6. Evaluation Workflow

1. Load evaluation cases and expected labels.
2. Resolve the local AI model.
3. Execute classification.
4. Validate classifier responses.
5. Record predictions and execution errors.
6. Calculate evaluation metrics.
7. Collect reproducibility metadata.
8. Generate timestamped JSON reports.
9. Evaluate applicable safety quality thresholds.
10. Visualize results through the dashboard.

## 7. Error Handling

The framework implements:

- HTTP response validation.
- AI output contract validation.
- Execution error reporting.
- Hybrid review routing on classifier failure.
- Incomplete report rejection by the quality checker.
- Invalid metric rejection.
- Dataset validation in the hybrid benchmark runner.

Further input validation is required for the prompt benchmark runner.

## 8. Software Testing Architecture

The automated test suite includes:

- Unit testing.
- API contract testing.
- Dataset validation.
- Benchmark integration testing.
- Quality gate testing.
- Command-line interface testing.
- Streamlit application testing.

External AI interactions are mocked during software testing.

The latest confirmed test run contains 214 passing tests with approximately 97% combined statement and branch coverage.

## 9. Continuous Integration

The GitHub Actions workflow is configured to perform:

- Dependency installation.
- Syntax validation.
- Dataset checksum verification.
- Automated software testing.
- Coverage threshold enforcement.
- QA report artifact generation.

The workflow is designed to operate without live AI inference.

GitHub-hosted execution remains subject to verification.

## 10. Reproducibility

The framework records available information about:

- Dataset checksums.
- Prompt versions and fingerprints.
- Model names.
- Inference settings.
- Git revision and repository state.
- Execution environment.
- Benchmark timestamps.

These controls improve experimental traceability but do not guarantee identical AI outputs.

## 11. Security and Privacy Boundaries

The framework is designed for local experimentation using synthetic data.

The dashboard is intended to run on localhost.

Production authentication, authorization, encrypted transport, operational monitoring and secure multi-user deployment are outside the current implementation scope.

## 12. Architectural Limitations

- No production moderation infrastructure.
- No operational human review queue.
- No persistent database.
- No distributed inference architecture.
- No validated production throughput.
- No independent safety certification.

## 13. Architecture Status

The current architecture supports reproducible AI evaluation, automated software testing and experimental safety quality enforcement.

It must not be interpreted as a production-ready child safety platform.
