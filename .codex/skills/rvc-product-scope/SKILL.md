---
name: rvc-product-scope
description: Review or improve RVC Vocal To Voice product scope, roadmap, Phase 1 requirements, MVP boundaries, personas, workflows, and planning documents. Use when Codex is asked to clarify what belongs in the RVC POC, strengthen product requirements, compare a feature request against the roadmap, or turn current planning docs into PM-ready scope decisions.
---

# RVC Product Scope

Use this skill to keep product planning grounded in the repository's current RVC Vocal To Voice intent: train a consented target voice and convert an existing song or guide vocal so it sounds sung by that target voice.

## Workflow

1. Read the source documents listed in `references/scope-checklist.md`.
2. Classify the requested work as one of:
   - Phase 1 POC requirement
   - Phase 2 studio workflow
   - Phase 3 rights-controlled platform
   - Later production workflow or SDK
   - Out of scope for this product
3. Preserve the core product constraints:
   - Input audio remains central.
   - RVC/SVC conversion is the primary technical direction.
   - Consent, rights, traceability, and auditability are product requirements, not optional operations.
4. Produce PM-facing output:
   - Scope decision
   - Affected users and workflows
   - Required document updates
   - Acceptance criteria or open questions

## Output Rules

- Write in Korean unless the target document is English.
- Do not add implementation details that belong in engineering docs unless they change product requirements.
- If a requirement touches consent, rights, model state, or audit logs, invoke or follow `rvc-rights-policy-gates`.
- If a requirement touches audio validation, conversion quality, feedback, or QC, invoke or follow `rvc-quality-qc`.
