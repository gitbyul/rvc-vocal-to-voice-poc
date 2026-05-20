# Supertonic V3 IA Roadmap

## 1. IA Principles

The IA should expand by phase rather than exposing every future capability from the beginning.

- Phase 1 should stay focused on a small Voice Lab.
- Phase 2 adds organization, project, voice model, and rights-management IA.
- Phase 3 adds production iteration, collaboration, approval, billing, and reporting.
- Phase 4 adds rights-holder and IP operations portals.
- Phase 5 adds developer and SDK IA.

## 2. Phase 1: Voice Learning TTS POC

User IA:

```text
Voice Lab
├─ Start
│  ├─ POC Guide
│  ├─ Consent
│  └─ Recording/Upload Guide
├─ My Voice
│  ├─ Upload Samples
│  ├─ Quality Check Result
│  └─ Re-upload Guidance
├─ My Voice Model
│  ├─ Training Status
│  ├─ Model Info
│  └─ Retraining Request
├─ TTS Generation
│  ├─ Text Input
│  ├─ Basic Options
│  ├─ Generate
│  └─ Job Status
├─ Results
│  ├─ Preview
│  ├─ Download
│  └─ Quality Feedback
└─ My Data
   ├─ Consent History
   ├─ Uploaded Files
   ├─ Generation History
   └─ Deletion Request
```

Operator IA:

```text
POC Admin
├─ Dashboard
├─ Users
├─ Voice Samples
├─ Training Jobs
├─ TTS Jobs
└─ Quality Feedback
```

## 3. Phase 2: B2B Creator Studio

```text
Creator Studio
├─ Dashboard
├─ Projects
├─ Generation Studio
├─ Voice Models
├─ Review/Approval
├─ Usage History
└─ Organization Admin
```

## 4. Phase 3: Production Studio

```text
Production Studio
├─ Projects
├─ Editor
├─ Version Management
├─ Collaboration
├─ License/Policy
└─ Usage/Billing
```

## 5. Phase 4: Artist Voice Platform

```text
Rights Holder Portal
├─ Dashboard
├─ Artist/Character Voices
├─ Contracts/Consent
├─ Content Usage
├─ Revenue/Settlement
└─ Disputes/Takedown
```

## 6. Phase 5: Developer and Realtime SDK

```text
Developer Console
├─ Getting Started
├─ API Keys
├─ SDK Docs
├─ Sandbox
├─ Realtime Sessions
└─ Usage/Quota
```

## 7. Recommendation

Start with Voice Lab in Phase 1. Do not introduce organization management, full project workflows, or rights-holder portals before the engine POC proves user voice learning and TTS generation quality.

However, Phase 1 data should be modeled so voice samples, consent records, voice models, generated outputs, and quality feedback can later attach to organizations, projects, licenses, rights holders, and API usage.
