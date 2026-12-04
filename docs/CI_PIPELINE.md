# Continuous Integration Pipeline

## Objective

Ensure consistent software quality through automated testing, dataset integrity validation and coverage enforcement.

## Environment

- GitHub Actions
- Ubuntu runner
- Python 3.14.4
- Pytest
- Pytest-cov

## Pipeline Stages

1. Repository checkout.
2. Python environment configuration.
3. Dependency installation.
4. Python syntax validation.
5. Dataset checksum verification.
6. Automated software testing.
7. Statement and branch coverage evaluation.
8. QA artifact generation.

## Software Quality Criteria

- All selected software tests must pass.
- Combined coverage must be at least 95%.
- Dataset integrity checks must pass.
- Python syntax validation must succeed.

## QA Artifacts

| Artifact | Purpose |
|---|---|
| coverage.xml | Machine-readable coverage report |
| htmlcov/ | Human-readable coverage report |
| test-results.xml | JUnit-compatible test results |

## AI Safety Evaluation

Live model benchmarks are excluded from the standard software CI pipeline.

External model interactions are mocked during software testing.

AI safety performance is evaluated separately using local Ollama benchmarks and experimental safety quality thresholds.

## Current Local Coverage

- Overall coverage: 99%
- Core source modules: 100%
- Hybrid benchmark runner: 97%
- Prompt benchmark runner: 98%
- Quality gate CLI: 98%

## Limitations

Successful software CI execution does not establish AI safety or production readiness.

GitHub-hosted workflow execution must be verified after repository publication or synchronization.

The current AI classifier does not meet all experimental safety acceptance criteria.