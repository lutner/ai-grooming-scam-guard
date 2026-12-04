# Reproducibility and Evidence Integrity

## Historical Benchmark Evidence

Original benchmark reports are preserved without modification.

The evaluation archive includes dataset fingerprints, model configuration, prompt fingerprints where applicable, execution metrics and historical Git revision metadata.

## Pre-publication Git History Maintenance

Before public repository publication, local Git author, committer and release tag email metadata was updated to use a GitHub-provided noreply address.

The operation preserved:

- All 18 original commits.
- All four development branches.
- All four release tags.
- Original commit file trees.
- Parent relationships and merge topology.
- The initial remote repository commit.
- Dataset and benchmark evidence integrity.

As a result, 17 historical commit identifiers changed.

Original Git identifiers inside benchmark reports were intentionally retained to preserve evidence integrity.

A local old-to-new commit mapping was generated during the maintenance procedure.

## Verification

The history maintenance procedure included Git object integrity verification, commit tree comparison and email metadata validation.

All archived dataset and benchmark evidence checksums were successfully verified.

The subsequent local software verification run produced:

- 220 passing automated tests.
- 15 deselected live benchmark tests.
- 98.28% combined statement and branch coverage.
- 97% dashboard coverage.
- A passing 95% software coverage quality gate.

## Reproducibility Limitations

Historical benchmark runs were conducted with uncommitted source changes.

Consequently, neither the original nor rewritten Git identifiers guarantee exact reconstruction of the source state used during those experiments.

These limitations are retained transparently.

## Safety Acceptance

Software reliability verification does not establish AI classification safety.

The final AI safety quality gate remains failed, and production deployment remains rejected.
