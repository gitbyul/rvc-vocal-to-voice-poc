# Supertonic V3 MVP Roadmap

## 1. Product Direction

Supertonic V3 will be built as a unified voice engine that can learn a user's voice and expand into TTS, voice generation, singing generation, and managed voice IP services.

The priority is now:

1. First build a POC where a user's voice is learned and text can be synthesized as TTS in that user's voice.
2. Then expand the same foundation into B2B Creator Studio, official voice model management, artist voice platform, and realtime SDK products.

Initial product components:

- Voice Learning POC: a limited POC for voice upload, model training, and TTS output.
- Voice Model Registry: basic state, owner, consent, and usage-scope management for learned voice models.
- TTS Engine API: internal API that synthesizes text using a learned voice model.
- Audit & Consent Layer: basic tracking for training consent, generation history, and output traceability.

## 2. MVP Phases

### Phase 1: User Voice Learning TTS POC

Goal: verify that Supertonic V3 can learn from a user's voice samples and generate TTS audio from arbitrary text in a voice similar to that user.

Primary users:

- Internal research, development, and QA users.
- Limited internal pilot users.
- Product and business stakeholders evaluating voice-learning quality.

Core capabilities:

- Test user or account identification.
- Voice sample upload.
- Recording guide and minimum data requirements.
- Voice data validation for format, duration, noise, and speech quality.
- Voice learning job creation and status tracking.
- User-specific voice model creation.
- Text-based TTS generation.
- Audio preview and download.
- Basic audit logs for training data, models, and generated TTS results.
- Consent and usage-scope record.
- Failure reason and quality feedback capture.

Exit criteria:

- A user can upload required voice samples and start a training job.
- A user-specific voice model is created after training.
- A user can enter text and generate TTS output similar to their own voice.
- Generated output is traceable to user, model, input text, and generation time.
- Similarity, intelligibility, and naturalness can be evaluated against POC quality criteria.

### Phase 2: Rights-Controlled B2B Creator Studio MVP

Goal: validate that a B2B customer organization can generate usable voice or vocal assets from approved voice models in a rights-safe environment.

Core capabilities:

- Organization onboarding.
- User invitation and role management.
- Project workspace.
- Text, lyrics, and optional melody guide input.
- Approved voice model selection.
- Voice model rights, consent, license, and status management.
- Generation job tracking.
- Audio preview and download.
- Draft, submitted, approved, and rejected asset states.
- Generation history and usage logs.
- Watermark metadata registration.

Exit criteria:

- A selected B2B customer can complete a generation workflow without operator help.
- The system can trace who generated what, with which model, and under which usage policy.
- Operators can suspend a user or model when policy or rights issues arise.

### Phase 3: Production Workflow Expansion

Goal: add iteration features and prepare for early paid pilots.

Core capabilities:

- Multilingual pronunciation controls.
- Emotion, speed, tone, and style controls.
- Section-level regeneration.
- Version history and comparison.
- Commercial-use license controls.
- Team workspace and approval flow.
- Billing-ready usage metering.

### Phase 4: Artist Voice Platform

Goal: operate official artist or character voice IP as a managed platform.

Core capabilities:

- Artist voice onboarding.
- Consent and contract metadata management.
- Model lifecycle management.
- Rights-holder dashboard.
- Revenue share reporting.
- Takedown, dispute, and audit workflows.
- Stronger content safety and abuse detection.

### Phase 5: Realtime Voice and Singing SDK

Goal: expose Supertonic V3 as a low-latency engine for games, virtual artists, live streaming, and interactive services.

Core capabilities:

- Realtime voice conversion SDK.
- Low-latency speech or singing rendering API.
- Unity, Unreal, or web SDK samples.
- Session-based permission and quota control.
- Runtime watermarking and streaming logs.
- Device and cloud deployment options.

## 3. Recommended Build Order

1. Validate the engine core through user voice learning and TTS output in Phase 1.
2. Build minimal traceability across training data, consent, models, and generated assets.
3. Expand the same structure into organization, rights-holder, and license-policy workflows in Phase 2.
4. Add production controls, billing, rights-holder dashboards, and SDKs in later phases.

## 4. Key Product Principles

- The first proof point is: can the system speak text in my learned voice?
- Voice learning requires explicit consent, data retention rules, and deletion rules.
- Every learned model and generated output must be tied to user, input, model version, and timestamp.
- Phase 1 is a POC for engine capability and quality thresholds, not a full commercial product.
- A minimum rights-control structure should exist from Phase 1 so later B2B/IP products can build on it.
