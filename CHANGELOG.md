# Changelog

All notable changes to AI Grooming & Scam Guard are documented in this file.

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