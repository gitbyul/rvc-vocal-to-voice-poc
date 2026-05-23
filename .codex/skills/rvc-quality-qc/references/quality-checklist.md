# RVC Quality QC Checklist

## Source Documents

Read these first:

- `docs/quality/product-quality.md`
- `docs/quality/voice-conversion-quality-evaluation.md`
- `planning/phase-1-requirements_ko.md`
- `planning/development/steps/09-quality-qc_ko.md`
- `docs/engineering/testing-strategy.md`

## Stage Criteria

### Training Data

- File format, duration, sample rate, channels, volume, clipping, silence ratio, duplicate files, noise.
- Output should specify whether a failure blocks training or only warns the user.

### Preprocessing and Segmentation

- Segment duration, silence trimming, loudness normalization, clipping after processing, duplicate segments, and rejected segment count.
- Results should link each accepted or rejected segment to the voice dataset and validation report.

### Vocal Preparation

- Input type: full song, vocal stem, or guide vocal.
- Full-song inputs require separation quality review and a warning when separation artifacts may degrade conversion.

### Training, Feature Extraction, and Indexing

- Training completion, failed epochs or steps, feature extraction errors, retrieval index generation, model checkpoint availability, and model eligibility.
- Failures should keep the model inactive until retraining or operator review.

### Conversion Inference

- Selected model eligibility, input audio hash, conversion option validity, pitch extraction stability, runtime failure, and generated artifact completeness.

### Conversion Output

- Target voice similarity
- Melody and rhythm preservation
- Pitch stability
- Pronunciation and lyric flow preservation
- Clarity
- Noise, cracking, robotic artifacts, and harshness
- Naturalness and musical usability
- Processing time or latency
- Conversion success and stability

### Preview Mix and Download

- Preview mix audibility, converted stem alignment, download policy, artifact references, and user-facing warnings for known quality issues.

### Operator QC

- Manual review outcome, reason codes, timestamped issue notes, reviewer ID or role, and whether the result is approved, rejected, or needs retry.

### Feedback

- Feedback must connect to conversion job, model, input audio, output audio, options, and problem timestamps.
- Use both numeric ratings and free-form comments.
- Include similarity, pitch stability, pronunciation preservation, clarity, naturalness, artifacts, processing time, and conversion stability.

## Acceptance Criteria Pattern

- Given training audio has excessive clipping, when validation runs, then the system must block or warn according to the configured quality policy and record the validation result.
- Given vocal separation produced audible bleed or artifacts, when the user starts conversion, then the system must show a quality warning before proceeding.
- Given a converted result is reviewed, when feedback is submitted, then similarity, pitch stability, pronunciation preservation, naturalness, artifact score, timestamped issue notes, and free-form comments must be linked to the conversion job.
