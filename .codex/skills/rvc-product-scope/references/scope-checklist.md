# RVC Product Scope Checklist

## Source Documents

Read these first when reviewing product scope:

- `planning/index.md`
- `planning/mvp-roadmap_ko.md`
- `planning/phase-1-pre-requirements_ko.md`
- `planning/phase-1-requirements_ko.md`
- `planning/ia-roadmap_ko.md`
- `planning/service-domain-research_ko.md`
- `docs/quality/product-quality.md`

## Phase Fit

- Phase 1: consented voice training, voice dataset upload, audio validation, RVC model training, retrieval index generation, source audio upload (full song, vocal stem, or guide vocal), optional vocal separation, RVC conversion, preview/download, quality feedback, audit logs.
- Phase 2: project workspace, model library, versioned conversion results, stem management, presets, comparison listening, usage statistics.
- Phase 3: organization accounts, roles, rights holder records, license period/scope, approval workflow, policy blocks.
- Phase 4: section-level reconversion, pitch/timing/pronunciation correction, harmonies, DAW export, team review.
- Phase 5: low-latency SDK, streaming sessions, runtime monitoring, watermarking.

## PM Review Questions

- Who is the primary user for this requirement: test user, music producer, or internal operator?
- What user problem does it solve and why does it belong in the current phase?
- What measurable completion or success condition proves it works?
- What is explicitly out of scope?
- Which rights, consent, traceability, or quality gates are required before the flow can proceed?
- Which existing planning or docs files must change in the same update?
