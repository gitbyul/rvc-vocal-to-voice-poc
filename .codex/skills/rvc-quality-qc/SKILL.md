---
name: rvc-quality-qc
description: Define, review, or improve RVC vocal conversion quality criteria, audio validation rules, QC reports, feedback forms, acceptance criteria, and testable quality gates. Use when Codex works on training data quality, vocal separation quality, pitch extraction, voice similarity, pronunciation preservation, noise/artifacts, naturalness, preview mixes, or user feedback documents.
---

# RVC Quality QC

Use this skill to turn subjective audio quality expectations into testable PM and QA artifacts.

## Workflow

1. Read `references/quality-checklist.md` and the quality source documents it lists.
2. Split quality by stage:
   - Training data upload and validation
   - Preprocessing and segmentation
   - Vocal separation or source vocal preparation
   - RVC training and retrieval index generation
   - Conversion inference
   - Preview mix and download
   - User feedback and operator QC
3. For each stage, define:
   - Quality signal
   - Blocking threshold or warning condition
   - User/operator message
   - Logged metric or feedback field
   - Acceptance criteria
4. Call out unknowns that require listening tests or model experiments.

## Output Rules

- Prefer measurable criteria, but preserve subjective listening dimensions where needed.
- Always include voice similarity, pitch stability, pronunciation preservation, noise/artifacts, naturalness, and rhythm/melody preservation for conversion outputs.
- Do not claim objective audio thresholds unless a project document already defines them; mark them as TBD or experiment-backed.
- Link quality findings back to model, input audio, conversion options, result audio, and feedback records.
