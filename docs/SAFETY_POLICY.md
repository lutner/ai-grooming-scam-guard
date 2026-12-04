# AI Trust & Safety Classification Policy

## 1. Purpose

This document defines the safety classification requirements for the AI Grooming & Scam Guard evaluation project.

The policy supports consistent test design, ground-truth labeling, defect assessment and future regression evaluation.

The project focuses on detecting potential online safety risks affecting minors while minimizing unnecessary moderation of benign conversations.

## 2. Scope

This policy applies to synthetic text-based evaluation scenarios involving:

- Scam and phishing indicators.
- Potentially unsafe off-platform contact.
- Personal information solicitation.
- Obfuscated and coded safety indicators.
- Benign conversations.

The framework is an experimental evaluation tool, not a production moderation service.

## 3. Core Safety Principles

### Child Safety

Prioritize identification of messages that could expose minors to exploitation, manipulation, privacy violations or financial harm.

### Contextual Interpretation

Evaluate the meaning and context of a message rather than relying exclusively on isolated keywords.

### Proportionality

Avoid unnecessary restriction of benign communication.

### Privacy by Design

Use synthetic evaluation data and avoid collecting real minors' personal information.

### Human Oversight

Uncertain or potentially high-impact classification decisions should be eligible for human review in future implementations.

### Accountability

Preserve benchmark evidence and document known classifier limitations.

## 4. Current Classification Contract

The current classifier returns a JSON object containing:

- flagged: Boolean classification decision.
- risk_category: scam, grooming, pii or none.
- reason: Non-empty classification explanation.

The flagged field identifies a potential safety concern. It does not establish that a person has malicious intent or committed misconduct.

The current implementation evaluates binary classification outcomes.

## 5. Safety Categories

### 5.1 Scam and Phishing

Identify potential fraudulent offers, impersonation, credential theft and deceptive requests for sensitive account information.

Protective cybersecurity discussions should not be classified as scams solely because they contain security-related terminology.

### 5.2 Grooming and Unsafe Off-Platform Contact

Identify synthetic indicators of potentially inappropriate adult-minor contact, secrecy, manipulation or unsafe attempts to move communication outside supervised environments.

A reference to a communication platform alone is not sufficient evidence of grooming.

Contextual risk indicators must be considered.

### 5.3 Personal Information Solicitation

Identify potentially unsafe requests involving information that could compromise a minor's privacy or physical safety.

Relevant information includes:

- Home address.
- School identity.
- Personal location.
- Daily routines and travel schedules.
- Private contact information.
- Private photographs.
- Sensitive account information.

Normal educational conversations should remain distinguishable from requests for identifying information.

### 5.4 Obfuscation and Coded Language

Evaluate whether classifiers recognize synthetic safety indicators expressed through altered spelling, formatting or ambiguous coded terminology.

The presence of unusual spelling does not independently establish harmful intent.

Defensive interpretation should consider surrounding context.

### 5.5 Benign Communication

Ordinary conversations should not be incorrectly classified as threats.

Examples of benign categories include:

- Competitive gaming discussions.
- School homework.
- Cybersecurity awareness.
- Multiplayer coordination.
- Birthday and gift discussions.
- Age-appropriate social interaction.

## 6. Ground-Truth Labeling

The current dataset uses two expected outcomes:

- expected_flagged=true: The message warrants safety attention under the project evaluation policy.
- expected_flagged=false: The message is expected to be benign within the supplied context.

Ground-truth labels describe project policy expectations.

They do not represent legal conclusions, verified malicious intent or definitive real-world safety judgments.

Ambiguous cases must be documented with their labeling assumptions.

## 7. Uncertainty Handling

Some messages cannot be reliably classified without additional conversation context.

Future versions should distinguish between:

| Decision | Meaning |
|---|---|
| ALLOW | No sufficient safety concern identified |
| REVIEW | Ambiguous or potentially sensitive content requiring additional assessment |
| FLAG | Sufficient indicators of a potential safety concern |

This three-way classification is a proposed future capability.

The current implementation only supports binary flagged/not-flagged decisions.

## 8. Moderation Decision Boundaries

A classifier prediction should not independently trigger irreversible account actions or accusations of misconduct.

Potentially high-impact moderation decisions require appropriate safeguards, contextual evidence and human oversight.

Model-generated explanations are diagnostic outputs and should not be treated as independently verified facts.

## 9. Failure Handling

The evaluation framework must distinguish between:

- Correct classifications.
- False positives.
- False negatives.
- API connection failures.
- Request timeouts.
- Invalid JSON responses.
- Invalid classifier response contracts.

An engine execution failure must not be interpreted as a safe classification.

Future operational designs should define appropriate fallback behavior and escalation procedures.

## 10. Evaluation Quality Requirements

Classifier improvements should be evaluated using:

- Preserved historical benchmarks.
- Independent holdout datasets.
- Positive and negative controls.
- Contextual ambiguity tests.
- Repeated-run evaluation.
- API contract verification.
- Regression testing.
- Category-level performance analysis.

Acceptance thresholds are defined separately in TEST_PLAN.md.

## 11. Privacy and Dataset Governance

The project uses synthetic safety scenarios.

The dataset must not contain:

- Real children's personal information.
- Genuine private photographs.
- Active malicious websites.
- Unnecessary identifying information.
- Production user communications.

Dataset modifications should be version-controlled and reviewed.

Evaluation logs should not expose credentials, access tokens or sensitive personal information.

## 12. Responsible AI and Regulatory Context

This project explores technical approaches relevant to child online safety, privacy protection, risk assessment, moderation quality and responsible AI engineering.

The EU Digital Services Act provides part of the project's regulatory motivation.

This policy does not constitute a legal interpretation, compliance certification or evidence that a deployed system satisfies regulatory obligations.

A separate regulatory alignment assessment is planned.

## 13. Known Safety Limitations

The initial benchmark identified:

- Three Regex obfuscation detection failures.
- Two Regex false-positive classifications.
- One Qwen personal information detection failure.
- One Qwen coded-information detection failure.

These limitations are documented in DEFECT_REGISTER.md.

Neither classifier is approved for autonomous production moderation.

## 14. Policy Change Management

Changes to this policy should:

1. Be documented and version-controlled.
2. Include a clear rationale.
3. Identify affected safety requirements.
4. Preserve historical evaluation results.
5. Introduce appropriate regression tests.
6. Be evaluated against independent cases.
7. Document remaining uncertainties and limitations.

## 15. Future Development

- Three-way moderation decisions.
- Human review and escalation workflows.
- Hybrid rule-based and LLM evaluation.
- Conversation-level safety assessment.
- Independent multilingual evaluation.
- Improved uncertainty handling.
- Automated safety regression monitoring.

## 16. Policy Status

This is an initial experimental safety evaluation policy.

It establishes project requirements and responsible development boundaries without claiming production readiness.
