# Phase 1 Requirements Definition

## 1. Summary

Phase 1 delivers a POC for Supertonic V3 where a user's voice is learned and text input is synthesized as TTS in that user's voice.

The focus is engine validation. A user provides voice samples, the system creates a personal voice model, and the user generates speech from text using that learned voice.

## 2. Objectives

- Validate voice model training from user-provided samples.
- Generate text-based TTS using the learned model.
- Define and measure POC quality criteria for similarity, intelligibility, and naturalness.
- Link training data, models, generated outputs, and consent records.
- Build a foundation that can later expand into B2B Creator Studio and managed voice IP.

## 3. Target Users

### Test User

Provides voice samples and evaluates TTS results.

### Internal Operator

Manages POC users, training jobs, voice models, and generation jobs.

### Research and Development User

Analyzes engine quality, data requirements, processing time, and failure cases.

## 4. Core Scenarios

### Scenario 1: Register Voice Samples

1. User logs in or is identified as a test user.
2. User reviews and accepts voice-learning consent.
3. User reviews recording guidance and minimum data requirements.
4. User uploads voice files.
5. System validates format, duration, sample rate, noise, silence, and speech quality.
6. Valid files are included in the training dataset.
7. Invalid files show a clear failure reason and re-upload guidance.

### Scenario 2: Train Voice Model

1. User starts training.
2. System creates a training job.
3. Job status is tracked as queued, processing, completed, or failed.
4. A user-specific voice model is created after successful training.
5. Failure reason and retry availability are recorded if training fails.

### Scenario 3: Generate TTS

1. User selects an active learned voice model.
2. User enters text.
3. User selects allowed basic options such as language or speed.
4. System runs TTS generation.
5. User previews the generated audio.
6. User downloads the result if allowed.
7. System records generation history and input text hash.

### Scenario 4: Submit Quality Feedback

1. User listens to generated output.
2. User scores similarity, intelligibility, and naturalness.
3. User leaves comments.
4. Feedback is linked to the model, TTS job, and input text.

## 5. Functional Requirements

### 5.1 User Identification

- The system must identify test users.
- POC access must be restricted to approved users.
- Users must only see their own voice data, models, and generated results.
- Internal operators may view user and job lists for POC operations.

### 5.2 Consent Management

- Users must consent to voice data collection, AI model training, and TTS generation.
- Consent records must include user, consent version, timestamp, and usage scope.
- Users who do not consent must not be able to upload or train.
- Withdrawal or deletion requests must be recordable.

### 5.3 Voice Sample Upload

- Users must be able to upload voice files.
- The system must validate supported format, file size, and duration.
- The system must verify minimum training data duration.
- Uploaded files must be linked to the user.
- Original and processed files should be distinguishable.

### 5.4 Sample Quality Validation

- The system must validate sample rate, channels, duration, and silence ratio.
- The system should provide basic noise or speech quality results.
- Failure messages must be understandable to users.
- Operators and R&D users must be able to inspect detailed failure reasons.

### 5.5 Training Job Management

- Users must be able to start a training job.
- Training job statuses must include queued, processing, completed, failed, and canceled.
- Successful training must create a user-specific voice model.
- Failed jobs must preserve failure reasons for retry or re-upload.

### 5.6 Voice Model Management

- A voice model must include user ID, model ID, model version, status, and created timestamp.
- Model status must include training, active, failed, disabled, and deleted.
- Users may only generate TTS with their own active models.
- Operators must be able to disable a model.

### 5.7 TTS Generation

- Users must be able to request TTS from text input.
- Text length limits must be enforced.
- Minimal policy checks must be applied to risky or prohibited text.
- TTS jobs must have status tracking.
- Completed jobs must produce audio output.

### 5.8 Preview and Download

- Users must be able to preview completed TTS audio in the browser.
- Users may download the result if POC policy allows it.
- Output files must be linked to user, model, input hash, and generation time.

### 5.9 Quality Feedback

- Users must be able to score similarity, intelligibility, and naturalness.
- Users must be able to leave comments.
- Feedback must be linked to the TTS job.
- Operators and R&D users must be able to review feedback.

### 5.10 Audit Logs

- The system must log consent, upload, validation, training start, training completion, training failure, TTS generation, preview, download, and feedback submission.
- Logs must include actor, action, target, timestamp, and key metadata.

## 6. Data Entities

- User
- Consent Record
- Voice Sample
- Training Job
- Voice Model
- TTS Job
- Generated Audio
- Quality Feedback
- Audit Event

## 7. In Scope

- Restricted user access.
- Voice-learning consent.
- Voice sample upload.
- Basic voice sample validation.
- Async training job.
- User-specific voice model.
- Text-based TTS generation.
- Preview and download.
- Quality feedback.
- Basic audit logs.

## 8. Out of Scope

- Public signup.
- Billing.
- B2B organization management.
- Official rights-holder contract management.
- Singing generation.
- Realtime voice conversion.
- Team collaboration.
- Public API.
- Mobile app.

## 9. Success Metrics

- Voice sample validation pass rate.
- Training success rate.
- Average and p95 training time.
- TTS generation success rate.
- Average and p95 TTS generation time.
- User-rated voice similarity.
- User-rated intelligibility.
- User-rated naturalness.
- Traceability rate across training data, model, and generated output.

## 10. Acceptance Criteria

- User can accept consent and upload voice samples.
- System validates basic quality of uploaded samples.
- User can start training and track status.
- User-specific voice model is created after training.
- User can enter text and generate TTS similar to their own voice.
- Generated result can be previewed and downloaded.
- Training data, model, and TTS output are traceable to user and consent record.
