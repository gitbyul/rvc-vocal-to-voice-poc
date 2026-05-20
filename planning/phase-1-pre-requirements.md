# Phase 1 Pre-Requirements

## 1. Definition

Phase 1 is a POC where Supertonic V3 learns a user's voice and generates TTS audio from text in a voice similar to that user. The goal is not a commercial launch. The goal is to validate personal voice learning, voice model creation, text-based synthesis, quality evaluation, and basic traceability.

## 2. Priority Questions

- Can the system create a personal voice model from user-provided voice samples?
- Can the learned model generate TTS that reflects the user's voice characteristics?
- Does the output meet POC criteria for similarity, intelligibility, and naturalness?
- Can training data, models, and generated outputs be traced to the user and consent record?

## 3. Primary Users

### Internal Test User

Provides voice samples and evaluates the generated TTS result.

Needs:

- Understand upload or recording guidance.
- Track training status.
- Enter text and listen to synthesized speech in their learned voice.
- Submit quality feedback.

### Research and Development User

Validates training pipeline quality, data requirements, and failure cases.

Needs:

- Inspect uploaded sample quality.
- Inspect training job status and failure reasons.
- Compare model outputs across test sentences.

### Operations and Product User

Evaluates service feasibility.

Needs:

- Review training success rate, generation success rate, and processing time.
- Confirm minimal consent, retention, and deletion workflow.
- Review POC quality evaluation results.

## 4. Required Workflows

### Voice Enrollment

1. User logs in or is identified as a test user.
2. User reviews voice-learning consent.
3. User uploads or records voice samples.
4. System validates format, duration, silence, noise, and speech quality.
5. Valid samples are registered as a training dataset.

### Voice Model Training

1. User starts a training job.
2. System creates a training job.
3. User tracks job status.
4. A user-specific voice model is created after training.
5. If training fails, the system records failure reason and retry availability.

### TTS Generation

1. User selects an active learned voice model.
2. User enters text.
3. System runs TTS generation.
4. User previews the result.
5. User downloads the result if allowed.
6. User submits similarity, intelligibility, and naturalness feedback.

## 5. Required Policy

- Users must consent to voice data collection, model training, and TTS generation.
- POC usage is limited to internal validation or limited pilot use.
- Training data and generated outputs must be linked to user ID.
- The structure must support deletion or withdrawal requests.
- Uploading another person's voice without authorization is prohibited.
- Impersonation, fraud, political persuasion, sexual content, hate, and violence encouragement are prohibited.

## 6. MVP Must-Haves

- User identification or login.
- Voice-learning consent.
- Voice sample upload.
- Voice sample quality validation.
- Training job creation and status tracking.
- User-specific voice model creation.
- Text-based TTS generation.
- Audio preview.
- Audio download.
- Generation history and basic audit logs.
- Quality feedback capture.

## 7. Out of Scope

- Public signup.
- Billing.
- B2B organization management.
- External customer license contract management.
- Singing generation.
- Realtime voice conversion.
- Mobile app.
- Public API.
- Voice marketplace.

## 8. Completion Criteria

- A user can register voice samples and start training.
- The system validates basic sample quality.
- A user-specific voice model is created after training.
- The user can enter text and generate TTS similar to their own voice.
- The result can be previewed and downloaded.
- Training data, model, and TTS result are linked to user and consent record.
