# RVC Rights Policy Gate Reference

## Source Documents

Read these first:

- `docs/operations/privacy-consent-rights.md`
- `docs/operations/security.md`
- `docs/operations/observability.md`
- `docs/engineering/artifact-tracking.md`
- `planning/phase-1-requirements_ko.md`
- `planning/development/steps/02-consent-policy-gates_ko.md`
- `planning/development/steps/10-security-privacy-audit_ko.md`

## Required Gates

- Consent gate: voice upload, training, source audio upload, separation, and conversion cannot start without explicit consent and rights confirmation.
- Voice upload gate: voice samples without consent basis must be blocked or quarantined with a policy-denied audit event.
- Source audio upload gate: full songs, vocal stems, and guide vocals must have ownership or allowed-use confirmation before processing.
- Ownership gate: uploaded voice and source audio must be tied to the actor and allowed use scope.
- Model gate: only active, eligible, non-disabled models can be selected for conversion.
- Withdrawal gate: withdrawn or deleted consent must block future training/conversion and trigger model review or disablement.
- Download gate: download policy may restrict converted stems and preview mixes.
- Isolation gate: users must not access other users' models, input audio, converted audio, or audit records.
- Audit gate: login, consent, voice upload, source upload, preprocessing, training, indexing, separation, conversion, download, feedback, disablement, deletion, and policy denial must be traceable.

## Acceptance Criteria Pattern

Use this pattern when writing requirements:

- Given consent is missing or withdrawn, when the user attempts to start training, then the system must reject the request and record a policy-denied audit event.
- Given consent or rights confirmation is missing, when the user attempts to upload voice samples or source audio, then the system must block or quarantine the upload and record a policy-denied audit event.
- Given a voice model is disabled, when a user attempts conversion with that model, then the system must block conversion and explain that the model is unavailable.
- Given a user owns only their own assets, when they request another user's model or result, then the system must deny access without exposing asset metadata.
