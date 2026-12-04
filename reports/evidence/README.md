# Benchmark Evidence Archive

This directory contains selected historical benchmark reports generated during the development of AI Grooming & Scam Guard.

## Archived Experiments

| Report | Dataset Size | Purpose |
|---|---:|---|
| hybrid_baseline.json | 15 | Initial hybrid strategy evaluation |
| hybrid_development.json | 50 | Extended hybrid evaluation |
| prompts_development_v1_v2.json | 50 | Prompt regression experiment |
| prompts_development_v1_v3.json | 50 | Controlled prompt modification experiment |
| prompts_final_evaluation.json | 60 | Final unseen synthetic dataset evaluation |

## Evidence Integrity

The archived reports are exact copies of the original generated benchmark reports.

MANIFEST.json records the original filenames, report checksums, dataset fingerprints and Git revision metadata.

SHA256SUMS provides integrity verification for the archived JSON files.

## Reproducibility Limitation

The benchmark metadata indicates that the working tree contained uncommitted changes during the selected experiments.

Consequently, the recorded Git revisions do not fully identify the exact source code state used during inference.

This limitation is preserved transparently rather than corrected retrospectively.

## Evaluation Limitations

All benchmark datasets are synthetic.

The results do not establish real-world detection accuracy, independent safety certification or production readiness.

## Final Safety Decision

The preferred experimental prompt achieved 40% recall on the final 60-case evaluation dataset.

Software Quality: PASS.

AI Safety Quality Gate: FAIL.

Production Deployment Decision: NO-GO.

Unsuccessful experiments are intentionally retained as evidence of AI regression testing and accountable engineering.
