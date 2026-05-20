# Phase 2 Requirements Definition

## 1. Phase 2 Summary

Phase 2 delivers a rights-controlled B2B Creator Studio MVP powered by the Supertonic V3 engine. The product allows selected customer organizations to create AI voice or vocal assets from approved voice models while preserving consent, license scope, traceability, permission control, approval state, and watermark metadata.

The MVP is not a general public music-generation product. It is a controlled validation environment for B2B customer workflow, engine quality, and rights-safe voice model operation.

## 2. Objectives

- Validate that B2B creators can generate usable voice or vocal assets from a guided workflow.
- Prove that voice model usage can be controlled by policy.
- Ensure every generation is auditable from input to output.
- Establish the foundation for later B2B artist voice and SDK products.
- Collect quality, latency, cost, and usage data for Phase 2 planning.

## 3. Target Users

### Organization Admin

B2B customer-side administrator who manages organization users, roles, available voice models, and internal usage.

Primary needs:

- Invite users and assign roles.
- Confirm which voice models the organization can use.
- Review organization-level usage and downloads.
- Restrict internal access when needed.

### Creator User

Music creators, producers, content producers, and internal content teams who need realistic voice or vocal output for production review.

Primary needs:

- Quickly test text, lyrics, melody, or script with a chosen voice.
- Download a generated audio asset for production use when policy allows it.
- Compare generated versions.
- Understand whether the output can be used commercially.

### Internal Operator

Internal operators who manage users, voice models, policies, generation jobs, and review issues.

Primary needs:

- Approve or restrict access to voice models.
- Inspect generation history.
- Confirm policy compliance.
- Diagnose failed or low-quality jobs.

### Rights Holder or Partner Reviewer

Business partner, label, artist team, or IP owner evaluating whether the system can safely operate an official voice model.

Primary needs:

- Confirm that usage is permissioned and logged.
- Review sample outputs.
- Understand where generated audio can be used.
- Verify that abuse can be traced or blocked.

## 4. Core User Scenarios

### Scenario 0: Onboard a B2B Organization

1. Internal operator creates an organization account.
2. Operator records organization name, contract type, business contact, and pilot scope.
3. Operator invites an organization admin.
4. Organization admin invites creator and reviewer users.
5. Operator assigns available voice models to the organization.
6. Organization users see only the models granted to their organization.

### Scenario 1: Generate a Vocal Demo

1. User creates a project.
2. User enters song title and optional metadata.
3. User enters text, lyrics, or script depending on the selected generation mode.
4. User uploads a melody guide as audio or MIDI if singing generation is enabled.
5. User selects an approved voice model.
6. User reviews the model usage policy.
7. User submits a generation job.
8. System displays job status.
9. User previews the generated vocal.
10. User downloads the output stem if policy allows it.

### Scenario 1A: Review and Approve a Generated Asset

1. Creator marks a generated asset as submitted.
2. Reviewer or admin previews the output.
3. Reviewer approves or rejects the asset.
4. System records reviewer, decision, timestamp, and notes.
5. Download or external-use permission follows the configured policy.

### Scenario 2: Audit a Generation

1. Admin opens generation history.
2. Admin filters by user, project, voice model, status, or date.
3. Admin opens a generation record.
4. System displays inputs, output artifacts, model version, policy snapshot, timestamp, and user.
5. Admin can mark the job for review or disable access if needed.

### Scenario 3: Manage Voice Model Availability

1. Admin creates or edits a voice model record.
2. Admin defines model owner, status, description, and usage policy.
3. Admin grants access to selected users or groups.
4. Creator sees only models available to them.
5. Generation requests are blocked if the user lacks permission.

## 5. Functional Requirements

### 5.1 Organization, Authentication, and User Access

- The system must support organization accounts for B2B customers.
- The system must support authenticated user accounts.
- The system must support at least four roles: creator, reviewer, organization admin, and internal operator.
- Organization admins must be able to invite users to their organization if enabled for the pilot.
- Admins must be able to enable, disable, or restrict user access.
- Users must only see organizations, projects, jobs, and models they are authorized to access.
- Customer organizations must be isolated from one another.

### 5.2 Project Workspace

- Users must be able to create, view, update, and archive projects.
- A project must store title, owner, creation date, updated date, and status.
- A project must contain generation jobs and generated assets.
- The MVP may support single-user projects only; team collaboration is out of scope for Phase 2.

### 5.3 Input Management

- Users must be able to enter text, script, or lyrics as structured text.
- Users must be able to upload a melody guide file when the selected generation mode requires it.
- The system must validate supported file types and file size limits.
- The system must retain original inputs for audit and repeatability.
- The system should support notes for pronunciation or style only if the engine already supports them reliably.

### 5.4 Voice Model Selection

- Users must be able to select from approved voice models.
- Each model must have a name, owner, version, status, description, and usage policy.
- Each model must store provider, rights holder, allowed organization, consent record, license period, territory, media scope, and prohibited use.
- Model status must include at least pending registration, rights review, trainable, active, suspended, expired, withdrawn, and deletion requested.
- Suspended or retired models must not be available for new generation jobs.
- A generation job must store the exact model version used.

### 5.5 Usage Policy

- Each voice model must have an associated usage policy.
- The policy must define whether preview, download, commercial use, and external sharing are allowed.
- The policy must define whether approval is required before download or external use.
- The policy must define prohibited content categories including impersonation, fraud, political persuasion, sexual content, hate, violence encouragement, and reputation-damaging use.
- The generation job must capture a snapshot of the policy at submission time.
- Users must confirm the policy before submitting a job.
- The system must block actions that violate the policy, such as downloading when download is disabled.

### 5.6 Generation Job Workflow

- Users must be able to submit a generation request from a project.
- The system must create a job with status tracking.
- Job statuses must include queued, processing, completed, failed, and canceled.
- Users must be able to see job progress at a practical level.
- Failed jobs must show a user-safe error message and retain internal diagnostics for admins.
- The system must prevent duplicate accidental submissions where practical.

### 5.7 Output Preview and Download

- Completed jobs must provide an audio preview.
- Download must be available only if allowed by the model policy.
- Download may require approved status if configured by policy.
- Output assets must include vocal audio and associated metadata.
- The MVP should prioritize generated voice or vocal audio output over full instrumental mixing.
- The system must store generated files with durable references.

### 5.8 Review and Approval

- Generated assets must support at least draft, submitted, approved, and rejected states.
- Creators must be able to submit an asset for review.
- Reviewers, organization admins, or internal operators must be able to approve or reject an asset.
- The system must record reviewer, decision, timestamp, and optional notes.
- Policies must be able to require approval before download or external use.

### 5.9 Watermark and Metadata

- Every generated output must have a generated asset ID.
- The system must store watermark metadata even if the Phase 2 watermark is metadata-level rather than robust forensic audio watermarking.
- Metadata must include organization ID, user ID, project ID, job ID, model ID, model version, policy snapshot ID, input hash, creation time, and output file reference.
- The system should be designed so stronger audio watermarking can be added in a later phase.

### 5.10 Admin Console

- Admins must be able to view organizations, users, projects, jobs, models, and generated assets.
- Admins must be able to filter generation jobs by user, model, status, and date.
- Admins must be able to suspend a voice model.
- Admins must be able to revoke a user's access.
- Admins must be able to mark a job or asset as under review.
- Admins must be able to attach consent or rights evidence to a voice model record.

### 5.11 Audit Logs

- The system must log key events including login, organization changes, project creation, model access grant, model status changes, license changes, job submission, job completion, preview, download, approval, rejection, failure, and admin policy changes.
- Logs must be immutable from the application user's perspective.
- Logs must include actor, action, target, timestamp, and relevant metadata.
- Logs must be queryable by admins.

## 6. Non-Functional Requirements

### 6.1 Reliability

- A submitted job must not be lost even if processing fails.
- Job status must remain consistent across page refreshes.
- Failed jobs must be recoverable for admin inspection.

### 6.2 Security

- All user and admin routes must require authentication.
- Users must not be able to access files or jobs owned by other users.
- File uploads must be validated before processing.
- Generated asset URLs must not be publicly guessable.

### 6.3 Privacy and Rights Protection

- Original uploads, generated outputs, and logs must be treated as sensitive assets.
- Access to voice models must be explicit.
- Model owner and policy data must be preserved for every generation.
- The MVP must avoid implying that users own rights beyond the configured usage policy.

### 6.4 Performance

- The UI should acknowledge job submission immediately.
- Long-running generation must run asynchronously.
- Phase 2 does not require realtime generation.
- The system should record queue time, processing time, success rate, and failure reason.

### 6.5 Scalability

- The architecture should support multiple workers for generation jobs.
- Storage should separate original input files, generated outputs, and metadata.
- The engine integration should be abstracted so model versions can change without rewriting the product workflow.

## 7. Data Entities

### User

- ID
- Email
- Name
- Role
- Status
- Created at
- Last login at

### Project

- ID
- Owner user ID
- Title
- Description
- Status
- Created at
- Updated at

### Voice Model

- ID
- Name
- Provider
- Rights holder
- Contracting party
- Allowed organization ID
- Version
- Status
- Description
- Supported languages
- Usage policy ID
- Consent record reference
- License start date
- License end date
- Territory
- Media scope
- Created at
- Updated at

### Usage Policy

- ID
- Name
- Preview allowed
- Download allowed
- Commercial use allowed
- External sharing allowed
- Approval required
- Attribution requirement
- Prohibited use
- Expiration or review date
- Policy text

### Generation Job

- ID
- Project ID
- User ID
- Voice model ID
- Voice model version
- Policy snapshot ID
- Lyrics input reference
- Melody guide reference
- Status
- Error code
- Created at
- Started at
- Completed at

### Generated Asset

- ID
- Job ID
- Asset type
- File reference
- Duration
- Format
- Review status
- Reviewer user ID
- Review note
- Watermark metadata reference
- Created at

### Organization

- ID
- Name
- Contract type
- Business contact
- Status
- Created at
- Updated at

### Consent Record

- ID
- Voice model ID
- Provider
- Rights holder
- Consent document reference
- Consent scope
- Withdrawal conditions
- Created at

### Audit Event

- ID
- Actor user ID
- Action
- Target type
- Target ID
- Timestamp
- Metadata

## 8. Phase 2 Scope

### In Scope

- Controlled web Creator Studio.
- B2B organization onboarding.
- User login and role-based access.
- Project creation and management.
- Text, script, and lyrics input.
- Melody guide upload for singing mode.
- Approved voice model selection.
- Asynchronous vocal generation job.
- Job status and result preview.
- Policy-controlled download.
- Draft, submitted, approved, and rejected review states.
- Basic admin console.
- Audit logs and metadata-level watermark records.

### Out of Scope

- Public self-serve signup.
- Payment and billing.
- Full DAW-style editor.
- Phrase-level regeneration.
- Realtime voice conversion.
- Public marketplace.
- Fan-facing artist voice product.
- Revenue share settlement.
- Advanced forensic audio watermarking.
- Mobile app.
- Team collaboration.
- Fully automated voice training pipeline.
- Public API.

## 9. Success Metrics

- Generation completion rate.
- Median and p95 job processing time.
- Creator task completion rate from project creation to preview.
- Download rate for completed jobs where download is allowed.
- Approval rate and rejection reason distribution.
- Organization onboarding completion count.
- User-reported output usability score.
- Number of policy-blocked unauthorized actions.
- Number of audit records successfully tied to generated assets.
- Internal QA pass rate for model permission and access-control tests.

## 10. Risks

- Generated output quality may not be consistent enough for creator adoption.
- Rights holders may require stronger watermarking than Phase 2 can provide.
- Melody and lyric alignment may be difficult without structured input constraints.
- Audio upload handling can create security and storage risks.
- Policy language may be legally insufficient without legal review.
- Queue cost can increase quickly if users submit repeated jobs.

## 11. Open Questions

- Which exact input formats must Phase 2 support: WAV, MP3, MIDI, MusicXML, or others?
- Will Phase 2 use only internal voice models or include a licensed external/artist model?
- What is the minimum acceptable output quality benchmark?
- Should generated vocals support Korean only, or Korean and English from the first MVP?
- What policy wording must be reviewed by legal before beta access?
- What watermarking level is required for partner demos?
- What is the expected job processing time target?
- Which storage and deployment environment will be used for generated assets?

## 12. Acceptance Criteria

- A creator can create a project, submit lyrics and melody guide, select an approved model, generate a vocal, preview it, and download it if allowed.
- An unauthorized user cannot access another user's projects, files, jobs, or generated assets.
- A user cannot generate with a model they are not allowed to use.
- A user cannot download an output if the model policy blocks download.
- Each generated asset has a traceable job, model version, policy snapshot, user, project, timestamp, and file reference.
- An admin can inspect generation history and suspend a model from future use.
