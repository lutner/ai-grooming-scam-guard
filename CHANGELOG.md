# Changelog

All notable changes to AI Grooming & Scam Guard are documented in this file.
## [0.4.1] - 2026-12-05

### Fixed

- Resolved GitHub Actions Python environment compatibility issue.
- Pinned the CI runner to Ubuntu 24.04 to support Python 3.14.4.
- Successfully verified GitHub-hosted continuous integration.

### Improved

- Added CI status and software quality badges to README.
- Improved visibility of software verification and AI safety acceptance results.

### Verification

- Local automated tests: 220 passed.
- Local combined statement and branch coverage: 98.28%.
- GitHub Actions: PASS.
- AI Safety Quality Gate: FAIL.
- Production Deployment: NO-GO.

No changes to classifier logic, datasets, prompts or historical benchmark evidence.

## [0.4.0] - 2026-12-04

### Added

- Hybrid classification engine with OR, AND and Consensus strategies.
- Hybrid decision metrics and comparative benchmark runner.
- Extended 50-case synthetic development dataset.
- Final 60-case synthetic evaluation dataset.
- Versioned AI prompt management and SHA-256 fingerprints.
- Comparative prompt regression testing.
- Automated safety quality gates and command-line report evaluation.
- Streamlit evaluation dashboard.
- Automated dashboard testing with Streamlit AppTest.
- GitHub Actions software QA workflow.
- Historical benchmark evidence archive.
- AI governance framework, risk assessment, model card and architecture documentation.
- Final safety evaluation report.

### Improved

- Benchmark integration testing.
- Dataset validation and integrity verification.
- Evaluation traceability.
- Dashboard test isolation.
- Software coverage enforcement.
- Project documentation and reproducibility.

### Evaluation Results

- 220 confirmed automated tests passed.
- 98.28% combined statement and branch coverage.
- 125 synthetic evaluation cases across three datasets.
- Three evaluated AI prompt versions.
- Final Prompt v1 recall: 40%.
- Final Prompt v1 F1 score: 57.14%.
- Final Prompt v1 false negatives: 18 of 30 threat cases.

### Safety Decision

- Software Quality: PASS.
- AI Safety Quality Gate: FAIL.
- Production Deployment: NO-GO.

### Known Limitations

- Synthetic evaluation data and limited dataset representativeness.
- Significant classification failures.
- Incomplete source-state reproducibility for historical experiments.
- No operational human moderation workflow.
- GitHub-hosted CI execution not yet verified.

This release is intended for research, education and AI quality assurance portfolio demonstration.

## [0.3.0] - Unreleased

### Added

- Independent metrics unit tests.
- Mocked Ollama REST API contract tests.
- Independent Regex classifier unit tests.
- Benchmark reproducibility metadata.
- Dataset SHA-256 fingerprinting.
- Git revision and working tree metadata.
- Timestamped benchmark execution artifacts.
- Centralized Pytest configuration.
- Software QA and safety benchmark test markers.
- Source-code coverage reporting.
- Pinned Python dependencies.

### Changed

- Extracted classifier implementations into reusable Python modules.
- Separated evaluation metrics from Pytest reporting.
- Replaced hardcoded dataset size in benchmark reporting.
- Improved classifier response validation.
- Recorded automatically discovered Ollama model identifiers.

### Fixed

- Prevented partial benchmark executions from overwriting historical reports.
- Prevented standalone unit test executions from generating empty benchmark reports.
- Corrected incomplete model metadata reporting.

### Known Limitations

- Original classifier safety defects remain documented.
- Independent holdout evaluation is not yet implemented.
- Risk-category accuracy is not independently measured.
- Production moderation readiness has not been established.

## [0.2.0] - QA Documentation

### Added

- Recruiter-facing README.
- Formal Trust & Safety QA Test Plan.
- Safety Defect Register.
- Comparative Benchmark Report.
- AI Safety Classification Policy.
- Proposed safety acceptance criteria.

## [0.1.0] - Initial Evaluation Baseline

### Added

- Synthetic dataset containing 15 safety evaluation cases.
- Regex keyword classification engine.
- Qwen3:4b integration through Ollama.
- Parameterized Pytest evaluation framework.
- Confusion matrix reporting.
- JSON benchmark reports.
- Initial local comparative benchmark.

### Baseline Results

| Metric | Regex | Qwen3:4b |
|---|---:|---:|
| Threat recall | 70% | 80% |
| False positive rate | 40% | 0% |
| Obfuscation bypass | 100% | 33.33% |
| Accuracy | 66.67% | 86.67% |
| F1-score | 73.68% | 88.89% |

Seven engine-specific safety defect records were identified across six unique failing test cases.
