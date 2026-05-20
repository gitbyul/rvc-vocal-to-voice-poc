# Phase 2 Pre-Requirements

## 1. Definition

Phase 2 should be defined as a rights-controlled B2B Creator Studio, not only as an audio generation demo. The MVP must prove that a customer organization can use approved voice models to create, review, and download generated audio while the platform preserves consent, license scope, usage history, and operational control.

## 2. Primary Customer

Phase 2 should prioritize B2B content production organizations over open public creators.

Priority customer groups:

- Game studios
- Advertising and marketing agencies
- Video production companies
- Education content companies
- Audiobook, webtoon, and web novel platforms
- Virtual artist or IP operators
- Brand campaign teams

Secondary customer groups:

- YouTube and short-form creators
- Virtual character operators
- Podcast producers
- Independent game or video creators
- Voice actors, singers, and artists who provide their own voice

## 3. User Personas

### Content Producer

Needs to create multiple voice or vocal drafts quickly, compare versions, and download approved outputs for content production.

Pain points:

- Human voice recording is slow and costly.
- Revision recording creates scheduling friction.
- AI voice usage creates rights uncertainty.

### Brand or IP Manager

Needs to control how a brand, character, artist, or voice actor IP is used.

Pain points:

- Voice files can spread outside approved channels.
- Contract scope and actual usage are often disconnected.
- AI-generated content can create unclear responsibility.

### B2B Organization Admin

Needs to manage organization users, roles, voice models, usage, and internal policy.

Pain points:

- Internal use is difficult to track.
- Unauthorized voice use creates risk.
- Each customer may have different contract terms.

### Voice Provider or Rights Holder

Needs clear consent scope, usage visibility, and the ability to limit or revoke future use under defined conditions.

Pain points:

- Voice usage is difficult to monitor.
- Contract-exceeding usage can affect reputation and income.
- AI-generated voice can be confused with actual speech or singing.

## 4. Required Customer Workflows

### B2B Onboarding

- Create an organization account.
- Register organization and business contact details.
- Set contract type and usage scope.
- Invite team members.
- Assign roles.
- Expose only the voice models available to that organization.

### Voice Model Registration

- Register voice provider and rights holder information.
- Attach consent and rights evidence.
- Define license period, allowed use, prohibited use, media scope, territory, and commercial-use permission.
- Track model status from review to active use.
- Expose only approved active models in Creator Studio.

### Creator Studio Generation

- Create a project.
- Select an approved voice model.
- Enter generation input such as lyrics, script, melody guide, or voice prompt depending on enabled engine mode.
- Select basic options such as language, emotion, style, speed, or tone.
- Generate output.
- Preview results.
- Compare versions.
- Download final output if policy allows it.
- Preserve generation and download logs.

### Review and Approval

- Mark generated outputs as draft, submitted, approved, or rejected.
- Allow a producer, reviewer, or admin to inspect outputs.
- Restrict download or external use until approval where required by policy.
- Store approval and rejection history.

### Usage Review

- View generation volume by date range.
- Filter by user, project, voice model, and organization.
- Inspect a generated asset's input, model, policy, timestamp, preview, download, and approval history.

## 5. Rights, License, and Consent Requirements

Each voice model must store:

- Voice name
- Voice provider
- Rights holder
- Contracting party
- Allowed organization
- License period
- Territory
- Media scope
- Commercial-use permission
- Derivative-use permission
- External-distribution permission
- Prohibited use
- Consent document or consent record
- Current license status

Consent must explicitly cover:

- Voice data collection
- AI model training
- Generated voice use
- Purpose of use
- Use period
- Commercial use
- Third-party sharing
- Withdrawal conditions
- Whether post-use history can be viewed

License status should include:

- Pending registration
- Rights review
- Trainable
- Active
- Suspended
- Expired
- Withdrawn
- Deletion requested

## 6. Prohibited Use

Phase 2 policies should explicitly prohibit:

- Political persuasion, candidate support, or candidate attack
- Sexual content
- Hate, discrimination, or violence encouragement
- Fraud, phishing, or impersonation
- Defamation or reputation-damaging content involving the voice provider
- Advertising or commercial use outside the contract
- Real-person impersonation
- News or public notice content that may be mistaken for real speech

## 7. Watermarking and Audit

Phase 2 should prioritize operational traceability before advanced public watermark detection.

Required:

- Unique generated asset ID
- Generated file metadata linked to organization, user, model, timestamp, and input hash
- Download history
- Internal file naming or metadata policy for traceability
- Audit trail for model access, generation, preview, download, approval, rejection, and admin setting changes

Recommended:

- Evaluate inaudible watermarking.
- Evaluate watermark damage detection.
- Communicate watermark policy to customers.

## 8. MVP Must-Haves

Creator Studio:

- Login
- Organization-based access
- Project creation
- Text or lyrics input
- Approved voice selection
- Audio generation
- Preview
- Generated result list
- Download
- Basic generation options
- Generation history
- Draft and approved states

B2B voice model management:

- Organization-specific voice model list
- Voice model detail
- Rights holder and provider information
- License period
- Allowed and prohibited use
- Consent or evidence attachment
- Model status management
- Admin-only model editing

Admin and operations:

- Organization management
- User invitation
- Role management
- Usage dashboard
- Generation logs
- Download logs
- Voice model usage history
- Manual suspension of a voice model or user
- Misuse report or support contact path

## 9. Out of Scope

- Open public self-service signup
- Fully automated voice training pipeline
- Realtime voice conversion
- Live streaming integration
- Mobile app
- Complex billing
- Voice marketplace
- Rights-holder settlement
- Public API
- Advanced collaboration editor
- Multi-step workflow engine
- Automatic copyright infringement judgment
- Public watermark detection portal
- Large-scale localization
- DAW-level timeline editing
- Video editing

## 10. Key Questions

- Which B2B vertical is the first priority: game, advertising, content platform, or another group?
- Is the initial pilot paid or free?
- Are customer contracts standardized or negotiated one by one?
- Does the customer register voice models directly, or does the operations team do it?
- Is external commercial content allowed in Phase 2?
- Is a standard voice consent form already available?
- How are existing generated assets handled after license expiration or consent withdrawal?
- Is AI-generated voice disclosure required in final content?
- Is approval workflow mandatory in Phase 2?
- Should customer admins and internal operators be separate roles?
- Can operators view original input text, or only hashes and metadata?
- What languages and controls are required in Phase 2?
- Are failed jobs counted against usage?
- Which matters more for Phase 2: generation speed or output quality?

## 11. Completion Criteria

Phase 2 is complete when:

- At least one B2B organization can be onboarded.
- Organization-specific voice models can be registered and controlled.
- Consent and license information is connected to each voice model.
- A user can generate audio using an approved voice model in Creator Studio.
- A user can preview and download results according to policy.
- Generation, download, approval, and model usage logs are traceable.
- An operator can restrict a user or voice model.
- A customer can evaluate generated output in a real production scenario.
