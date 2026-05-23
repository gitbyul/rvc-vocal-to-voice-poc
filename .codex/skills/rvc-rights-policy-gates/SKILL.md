---
name: rvc-rights-policy-gates
description: Review or write requirements for RVC voice consent, ownership, source audio rights, model eligibility, withdrawal, deletion, download policy, user isolation, abuse prevention, audit logs, and policy-denied flows. Use when Codex works on planning, product requirements, operations docs, or acceptance criteria that touch consent, rights, sensitive voice assets, generated audio, or auditability.
---

# RVC Rights Policy Gates

Use this skill to make rights and consent enforceable in product documents and acceptance criteria. Treat rights gates as blocking product behavior, not legal footnotes.

## Workflow

1. Read `references/rights-gates.md` and the policy source documents it lists.
2. Identify every sensitive asset in the flow:
   - Consent record
   - Consent basis or reference
   - Voice sample
   - Training segment
   - Preprocessed or segmented training audio
   - Voice model checkpoint
   - Retrieval index
   - Source audio, source vocal, full song, or guide vocal
   - Input audio hash
   - Separated vocal stem
   - Instrumental stem
   - Converted stem
   - Preview mix
   - Feedback and audit event
3. For each state transition, define:
   - Required consent or ownership confirmation
   - Actor allowed to perform the action
   - Policy block condition
   - Audit event
   - User-facing error or operator review path
4. Ensure withdrawal, deletion, disabled model state, and denied download paths are represented.

## Output Rules

- Use must/shall style Korean requirements for policy gates.
- Include negative acceptance criteria: what must not happen when consent is missing, withdrawn, expired, or model state is disabled.
- Do not propose any training or conversion path that bypasses consent, ownership, model state, policy, or audit checks.
- If a policy changes product scope, also update or recommend updates to `planning/phase-1-requirements_ko.md`.
