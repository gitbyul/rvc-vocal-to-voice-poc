# RVC Vocal To Voice 백엔드 개발 작업 문서

## 상태

- 전체 상태: 초안 작성 완료
- 현재 Goal: G0 요구사항 재정의 및 개발 범위 고정
- 작성 기준일: 2026-05-20
- 적용 제품 방향: RVC 기반 Vocal To Voice / Singing Voice Conversion

## 목표

GUI 기반 UVR, Demucs, RVC WebUI 사용 흐름을 서버 환경에서 자동화한다. 사용자는 권리가 확보된 목표 목소리 데이터를 업로드해 RVC 보이스 모델을 만들고, 원본 노래 또는 가이드 보컬을 해당 목소리로 부른 것처럼 변환할 수 있어야 한다.

이 문서는 구현 전 개발 작업을 Goal 단위로 나누고, 각 파트에서 필요한 기능, 주의사항, 검증 기준, 실패 대응, 운영 전제를 상세히 정의한다.

최종 시스템은 다음 4개 엔진으로 구성한다.

```text
1. Voice Model Training Engine
   목표 보이스 데이터셋 -> RVC 모델 weight + retrieval index

2. Vocal Preparation Engine
   원본 노래 -> UVR + Demucs 앙상블 -> 깨끗한 vocal stem + instrumental/stems

3. Voice Conversion Engine
   vocal stem + target RVC model -> converted vocal

4. Mix & Export Engine
   converted vocal + instrumental/stems -> preview mix + downloadable assets
```

## 관련 문서

- `planning/index.md`
- `planning/development/index.md`
- `planning/phase-1-pre-requirements_ko.md`
- `planning/phase-1-requirements_ko.md`
- `planning/mvp-roadmap_ko.md`
- `planning/ia-roadmap_ko.md`
- `planning/rvc-model-research_ko.md`
- `docs/exec-plans/README.md`
- `docs/engineering/architecture.md`
- `docs/operations/security.md`
- `docs/operations/observability.md`
- `docs/operations/privacy-consent-rights.md`
- `docs/quality/product-quality.md`

## 참고 소스

- RVC WebUI: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- RVC FAQ: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/wiki/FAQ-%28Frequently-Asked-Questions%29
- Demucs: https://github.com/facebookresearch/demucs
- audio-separator: https://github.com/nomadkaraoke/python-audio-separator
- Celery Workers Guide: https://docs.celeryq.dev/en/latest/userguide/workers.html
- Celery Configuration: https://docs.celeryq.dev/en/stable/userguide/configuration.html
- FastAPI Background Tasks: https://fastapi.tiangolo.com/tutorial/background-tasks/
- PyTorch CUDA memory management: https://docs.pytorch.org/docs/main/notes/cuda.html#memory-management
- Docker Compose GPU support: https://docs.docker.com/compose/how-tos/gpu-support/
- Kubernetes GPU scheduling: https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/

## 영향 파일

문서 작업 범위:

- `planning/**`
- `docs/exec-plans/**`
- `docs/engineering/**`
- `docs/operations/**`
- `docs/quality/**`

향후 구현 작업 예상 범위:

- `backend/src/**`
- `backend/tests/**`
- `scripts/**`
- `docker/**`
- `backend/pyproject.toml`
- `requirements.txt`
- `.env.example`

## 단계별 실행 문서

이 문서는 전체 개발 계획의 원문이다. 실제 구현 작업을 시작할 때는 아래 단계별 문서를 기준으로 범위, 완료 조건, 검증을 확인한다.

- `planning/development/steps/00-requirements-scope_ko.md`
- `planning/development/steps/01-api-job-orchestration_ko.md`
- `planning/development/steps/02-consent-policy-gates_ko.md`
- `planning/development/steps/03-voice-model-training_ko.md`
- `planning/development/steps/04-vocal-preparation_ko.md`
- `planning/development/steps/05-rvc-voice-conversion_ko.md`
- `planning/development/steps/06-mix-export_ko.md`
- `planning/development/steps/07-celery-gpu-worker_ko.md`
- `planning/development/steps/08-cancel-retry-timeout_ko.md`
- `planning/development/steps/09-quality-qc_ko.md`
- `planning/development/steps/10-security-privacy-audit_ko.md`
- `planning/development/steps/11-deploy-runbook_ko.md`
- `planning/development/steps/12-verification-automation_ko.md`

## 아키텍처 개요

FastAPI는 업로드, 요청 검증, 권한 확인, Job 생성, 상태 조회, 결과 다운로드만 담당한다. UVR, Demucs, RVC 학습, RVC 변환 같은 긴 GPU 작업은 HTTP 요청 안에서 실행하지 않는다.

권장 흐름:

```text
Client
  -> FastAPI
  -> DB에 Job/Artifact/Audit 생성
  -> Celery enqueue
  -> Redis broker
  -> GPU Worker
  -> Object/File Storage 저장
  -> DB 상태 갱신
  -> Client polling 또는 SSE/WebSocket
```

계층:

```text
interface
  FastAPI routes, request/response schema

application
  job orchestration, policy check, consent check, audit write

domain
  job, voice model, artifact, consent, policy, state transition

model_runtime
  UVR adapter, Demucs adapter, RVC training adapter, RVC inference adapter

storage
  DB, object storage/local storage, Redis, audit event store
```

FastAPI `BackgroundTasks`는 같은 웹 프로세스 안에서 짧은 후처리를 실행하는 용도이므로 이 시스템의 GPU 작업에는 사용하지 않는다. GPU 작업은 반드시 Celery worker로 분리한다.

## 데이터 객체

### Job

공통 Job 필드:

```text
job_id
job_type: voice_training | source_separation | voice_conversion | mix_export
actor_id
tenant_id
status
progress_percent
current_step
celery_task_id
attempt
max_attempts
timeout_at
cancel_requested_at
started_at
finished_at
failure_code
safe_failure_message
internal_error_ref
trace_id
created_at
updated_at
```

제품 상태값:

```text
queued
validating
waiting_for_gpu
preprocessing
feature_extracting
training
indexing
separating
converting
mixing
running
cancel_requested
cancelled
succeeded
failed
timed_out
retrying
expired
```

Celery 내부 상태를 API에 그대로 노출하지 않는다. API 응답은 제품 상태값으로 매핑한다.

### Artifact

```text
artifact_id
owner_id
tenant_id
kind
storage_uri
content_type
size_bytes
sha256
duration_sec
sample_rate
channels
bit_depth
created_by_job_id
retention_policy
created_at
deleted_at
```

`kind` 예시:

```text
voice_dataset_raw
voice_dataset_segment
rvc_weight
rvc_index
source_audio
normalized_source_audio
uvr_vocal
uvr_instrumental
demucs_drums
demucs_bass
demucs_other
demucs_residual_vocal
rvc_input_vocal
converted_vocal
preview_mix
diagnostic_report
```

로컬 경로와 모델 경로는 API 응답에 포함하지 않는다. 외부에는 `artifact_id`와 권한 검사를 거친 다운로드 URL만 제공한다.

## 단계

### G0 요구사항 재정의 및 범위 고정

할 일:

- RVC/Singing Voice Conversion 기준으로 문서 기준을 고정한다.
- Phase 1의 중심 흐름이 `원본 보컬 -> 목표 목소리 보컬`임을 모든 문서에 반영한다.
- UVR+Demucs는 RVC 앞단의 Vocal Preparation Engine임을 명확히 한다.
- RVC 학습, 보컬 분리, 보컬 변환, 믹스/다운로드를 별도 Job으로 나눈다.

주의사항:

- 작곡, 실시간 변환을 Phase 1에 섞지 않는다.
- "목소리 학습"은 권리 확보된 단일 화자/가수 데이터 기준으로만 허용한다.
- 원본 노래 업로드 권리와 목표 보이스 학습 동의는 별개로 취급한다.

완료 조건:

- `planning/**` 문서가 RVC 기준으로 정리되어 있다.
- 폐기 문서가 최신 기획 문서와 섞여 있지 않다.
- Phase 1 범위와 제외 범위가 명확하다.

검증:

- `rg -n "RVC|Demucs|UVR|보컬 변환" planning/*.md` 결과로 최신 RVC 기준 문서가 확인되어야 한다.

### G1 API와 Job Orchestration 설계

할 일:

- FastAPI endpoint를 정의한다.
- Job 생성은 즉시 `202 Accepted`를 반환하고 Celery task를 enqueue한다.
- idempotency key를 지원해 중복 업로드/중복 변환 요청을 방지한다.
- DB를 제품 상태의 기준 저장소로 둔다.

필수 API:

```text
POST   /v1/voice-datasets
GET    /v1/voice-datasets/{dataset_id}
POST   /v1/voice-models/train
GET    /v1/voice-models/{voice_model_id}
POST   /v1/source-audios
POST   /v1/separation/jobs
POST   /v1/conversion/jobs
GET    /v1/jobs/{job_id}
POST   /v1/jobs/{job_id}/cancel
POST   /v1/jobs/{job_id}/retry
GET    /v1/jobs/{job_id}/events
GET    /v1/artifacts/{artifact_id}/download
POST   /v1/feedback/conversions
```

주의사항:

- API에서 직접 GPU 작업을 실행하지 않는다.
- FastAPI 응답에 로컬 경로, stack trace, 모델 파일명 전체 경로를 노출하지 않는다.
- Celery result backend를 제품 DB 대체 수단으로 쓰지 않는다.
- `cancel`은 즉시 강제 종료를 보장하지 않고 cooperative cancellation으로 설계한다.

완료 조건:

- OpenAPI schema 초안이 있다.
- Job 상태 전이표가 정의되어 있다.
- 각 Job type별 입력 artifact, 출력 artifact가 정의되어 있다.

검증:

- 업로드, 학습, 분리, 변환, 다운로드가 모두 artifact/job/audit로 연결되는지 추적한다.
- 같은 idempotency key로 두 번 요청해도 중복 Job이 생성되지 않아야 한다.

### G2 권리, 동의, 정책 게이트

할 일:

- 보이스 학습 동의와 원본 노래/보컬 사용 권리 확인을 분리한다.
- 학습 데이터 업로드 전에 consent record를 만든다.
- 변환 요청 전에 target voice model의 active 상태, 소유권, 사용 범위, 철회 여부를 확인한다.
- 다운로드 전에 변환 결과 사용 정책을 확인한다.

필수 정책:

- 본인 음성 또는 명시적으로 권리 확보된 음성만 학습 가능하다.
- 한 보이스 모델은 원칙적으로 한 명의 목표 화자/가수만 포함한다.
- 원본 노래 또는 보컬 stem의 업로드 권리는 사용자가 보증해야 한다.
- 외부 공개/상업 사용은 Phase 1에서는 기본 차단하거나 별도 flag로 명시한다.
- 동의 철회 시 원본 샘플, 전처리 파일, 모델 weight, index, 변환 결과, 공개 URL, cache 처리 정책을 기록한다.

주의사항:

- "업로드 동의"가 "학습 동의"나 "상업 사용 동의"를 의미하지 않게 한다.
- 음성 데이터는 생체정보에 준하는 민감 자산으로 취급한다.
- 실제 인물 사칭, 사기, 정치적 설득, 성적 콘텐츠, 혐오/폭력 조장 목적 사용을 금지한다.

완료 조건:

- Consent Record, Policy, Audit Event 스키마가 있다.
- 동의 없는 학습/변환/다운로드 경로가 없다.
- 모델 비활성화 또는 철회 상태에서 변환이 차단된다.

검증:

- 권리/동의 실패 테스트가 Job 생성 전에 실패해야 한다.
- 실패 응답은 사용자 친화적 메시지를 제공하고 내부 사유는 감사 로그에 남긴다.

### G3 Voice Model Training Engine

할 일:

- 학습용 보이스 데이터셋 업로드와 검증을 구현한다.
- RVC 전처리, f0 추출, HuBERT feature 추출, training, FAISS index 생성을 비동기 Job으로 실행한다.
- RVC WebUI를 제품 UI로 쓰지 않고 내부 runtime adapter 뒤에 격리한다.

권장 데이터 기준:

- 학습 데이터는 권장 10~50분이다.
- 고품질, 저노이즈, 음색이 균일한 데이터는 5~10분도 가능하나 재현성을 보장하지 않는다.
- 1분 미만 데이터는 기본적으로 거부한다.
- 반주, 강한 리버브, 코러스, 더블링, 관객 소리, 클리핑이 포함된 데이터는 감점 또는 거부한다.
- 변환할 곡의 음역과 비슷한 발화/가창 범위를 포함해야 한다.

RVC 내부 처리 기준:

```text
raw audio
-> ffmpeg decode
-> float32 normalize
-> silence-aware segmentation
-> 0_gt_wavs
-> 1_16k_wavs
-> f0 extraction
-> HuBERT feature extraction
-> train G/D
-> export inference weight
-> build FAISS index
```

필수 산출물:

```text
voice_model.pth
added_*.index
model_manifest.json
training_report.json
dataset_qc_report.json
```

`model_manifest.json` 필드:

```json
{
  "voice_model_id": "vm_...",
  "owner_id": "user_...",
  "consent_basis_id": "consent_...",
  "dataset_hash": "sha256...",
  "rvc_version": "pinned_commit_or_release",
  "sample_rate": "40k",
  "uses_f0": true,
  "f0_method": "rmvpe",
  "feature_dim": 768,
  "pretrained_g": "f0G40k.pth",
  "pretrained_d": "f0D40k.pth",
  "epochs": 200,
  "created_at": "..."
}
```

주의사항:

- 파일명/경로는 ASCII job id 기반으로 생성한다. 공백, 괄호, 한글 경로는 RVC/ffmpeg/filelist 오류를 유발할 수 있다.
- RVC 학습은 GPU 필수로 본다. 4GB VRAM은 가능성이 있으나 안정 운영 기준은 더 높게 잡는다.
- CUDA OOM은 batch size 감소 후 재시도한다. batch size 1도 실패하면 실패 처리한다.
- weight와 index의 sample rate, f0 여부, version이 맞지 않으면 모델 등록을 거부한다.
- 학습 중간 checkpoint와 inference 배포용 weight를 구분한다.

완료 조건:

- 하나의 테스트 데이터셋으로 RVC weight와 FAISS index가 생성된다.
- 모델 상태가 `training -> active`로 전환된다.
- 실패 시 실패 단계와 내부 로그가 남는다.

검증:

- 노이즈 과다, 다중 화자, 데이터 부족, 파일 손상 케이스를 테스트한다.
- index 누락 시 inference를 차단하거나 `index_rate=0` fallback 정책이 적용되는지 확인한다.

### G4 Vocal Preparation Engine: UVR + Demucs Pipeline C

할 일:

- 원본 노래를 RVC 입력용 보컬 stem과 반주/stem으로 분리한다.
- `audio-separator`를 통해 UVR 모델을 서버에서 headless 실행한다.
- Demucs를 CLI 또는 Python API로 실행한다.
- 후처리에서 sample alignment, phase inversion, stem 재합성, QC report를 생성한다.

권장 작업 디렉터리:

```text
runs/{job_id}/
  input/
    source.original.{ext}
    source.wav
    source.meta.json
  uvr_main/
    vocals.wav
    instrumental.wav
    uvr_main.log
    uvr_main.params.json
  demucs_stems/
    vocals.wav
    drums.wav
    bass.wav
    other.wav
    demucs.log
    demucs.params.json
  postprocess/
    main_vocal.wav
    instrumental_phase_inverted.wav
    instrumental_final.wav
    preview_mix.wav
    residual.wav
    alignment.json
    separation_report.json
  qc/
    qc_summary.json
```

Stage 1: UVR Main Split

- 입력 source.wav를 UVR/MDX 계열 모델로 `vocals.wav`, `instrumental.wav`로 분리한다.
- 모델명, 모델 파일 hash, segment/window/chunk 설정을 기록한다.
- UVR 모델은 자동 다운로드보다 사전 배포된 모델 registry를 권장한다.
- 출력 파일 누락 시 fail-fast한다.

Stage 2: Demucs Stem Split

- 입력은 원본이 아니라 UVR `instrumental.wav`를 기본으로 한다.
- Demucs로 `drums.wav`, `bass.wav`, `other.wav`, `vocals.wav`를 생성한다.
- Demucs `vocals.wav`는 남은 보컬 누수 진단용으로 보관한다.
- 기본 모델은 `htdemucs`, 고품질 모드는 `htdemucs_ft`로 둔다.

권장 Demucs 옵션:

```text
-n htdemucs
--segment 7
--overlap 0.25
--shifts 0 또는 quality 모드에서 2~4
--float32
-d cuda
```

Demucs 공식 문서 기준으로 `--segment`는 GPU 메모리를 줄이는 핵심 옵션이다. Hybrid Transformer 계열은 segment 최대값 제약이 있으므로 기본값을 보수적으로 둔다. `--shifts`는 품질을 올릴 수 있지만 실행 시간이 배수로 증가한다.

Stage 3: Post-processing

- 모든 WAV를 sample 단위로 source 길이에 맞춘다.
- phase inversion은 `source - main_vocal`로 instrumental 후보를 만든다.
- 단순 subtraction은 artifact를 반주에 주입할 수 있으므로 기본값은 UVR instrumental 우선, phase inversion은 QC/보정 후보로 둔다.
- `drums + bass + other`와 `instrumental_final`의 residual을 계산한다.
- clipping, LUFS/RMS, duration mismatch, vocal leakage score를 기록한다.

주의사항:

- phase inversion은 sample-aligned 오디오에서만 유효하다. 중간에 MP3 저장, 임의 resampling, silence trim이 들어가면 망가진다.
- 중간 파일은 WAV float32 또는 24-bit로 유지한다. MP3는 최종 미리듣기용으로만 사용한다.
- UVR와 Demucs 결과를 무조건 평균내면 comb filtering과 transient 손상이 생길 수 있다.
- backing vocal, chorus, reverb tail이 강한 vocal stem은 RVC 결과 품질을 떨어뜨리므로 report에 경고한다.
- Demucs 공식 저장소는 archived 상태이므로 버전과 weight를 lock한다.

완료 조건:

- 완성곡 입력에서 `main_vocal.wav`, `instrumental_final.wav`, `drums.wav`, `bass.wav`, `other.wav`, `separation_report.json`이 생성된다.
- 모든 output duration이 source와 정렬된다.
- 보컬 누수와 clipping 경고가 report에 남는다.

검증:

- mp3, wav, mono, stereo, 손상 파일, 긴 파일, 보컬이 없는 파일을 테스트한다.
- CUDA OOM mock 또는 강제 작은 segment fallback을 테스트한다.

### G5 RVC Voice Conversion Engine

할 일:

- 준비된 vocal stem을 목표 RVC 보이스 모델로 변환한다.
- `preview`, `balanced`, `quality` preset을 제공한다.
- 모든 변환 옵션을 JSON으로 저장해 재현성을 확보한다.

핵심 옵션:

```text
transpose 또는 f0_up_key
f0_method: rmvpe | pm | harvest | crepe
index_rate
protect
filter_radius
rms_mix_rate
resample_sr
f0_file
```

권장 기본값:

```json
{
  "preset": "balanced",
  "transpose": 0,
  "f0_method": "rmvpe",
  "index_rate": 0.65,
  "protect": 0.33,
  "filter_radius": 3,
  "rms_mix_rate": 0.25,
  "resample_sr": 0
}
```

프리셋:

```text
preview
  빠른 확인용. shifts/고품질 후처리 없음, 짧은 timeout.

balanced
  기본 품질. rmvpe, index_rate 0.5~0.75, protect 0.33.

quality
  긴 처리 허용. 더 안정적인 f0 method, 더 긴 chunk, 추가 후처리.
```

주의사항:

- 남성↔여성 변환은 transpose를 수동 조정해야 한다. +12/-12는 시작점일 뿐 고정 답이 아니다.
- index_rate를 너무 높이면 목표 음색은 강해지지만 학습 데이터 노이즈와 artifact도 강해질 수 있다.
- protect를 너무 낮추면 무성음 보호는 강해질 수 있으나 retrieval 효과가 약해질 수 있다.
- index 파일이 없으면 품질 경고를 남기고 `index_rate=0`으로 fallback하거나 변환을 차단한다.
- 변환 입력 vocal stem에 반주 잔여가 많으면 RVC 결과에 배경음 잔상이 생긴다.

완료 조건:

- active 보이스 모델과 vocal stem으로 `converted_vocal.wav`가 생성된다.
- 변환 옵션, 모델 버전, 입력 vocal hash, output artifact가 Job에 연결된다.
- 모델 disabled/deleted/withdrawn 상태에서는 변환이 차단된다.

검증:

- 같은 입력/모델/옵션으로 재실행 시 artifact 충돌 없이 attempt별 결과가 저장된다.
- 모델 weight/index/sample rate/f0 설정 불일치가 검출된다.

### G6 Mix & Export Engine

할 일:

- `converted_vocal.wav`와 `instrumental_final.wav`를 합쳐 preview mix를 만든다.
- 사용자가 다운로드할 수 있는 stem 세트를 구성한다.
- clipping 방지와 loudness normalization을 적용한다.

산출물:

```text
converted_vocal.wav
instrumental_final.wav
preview_mix.wav
drums.wav
bass.wav
other.wav
conversion_report.json
```

주의사항:

- preview mix는 검토용이지 최종 마스터가 아니다.
- 보컬과 반주를 합칠 때 peak clipping을 방지한다.
- 원본과 변환 보컬의 timing drift를 검사한다.
- phase inversion으로 만든 반주와 UVR instrumental 중 어느 것을 사용했는지 report에 남긴다.

완료 조건:

- preview mix와 stem 다운로드 artifact가 생성된다.
- 각 artifact에 checksum, duration, sample rate, channel 정보가 기록된다.

검증:

- preview mix peak가 0 dBFS를 넘지 않아야 한다.
- 다운로드 권한 없는 사용자는 artifact에 접근할 수 없어야 한다.

### G7 Celery GPU Worker와 VRAM 관리

할 일:

- CPU worker와 GPU worker queue를 분리한다.
- GPU worker concurrency는 GPU 1장당 1부터 시작한다.
- Celery prefetch를 1로 제한한다.
- GPU 작업 후 VRAM cleanup과 worker recycle을 적용한다.

권장 Celery 설정:

```python
worker_concurrency = 1
worker_prefetch_multiplier = 1
task_acks_late = True
task_reject_on_worker_lost = True
worker_max_tasks_per_child = 1
task_track_started = True
task_soft_time_limit = 25 * 60
task_time_limit = 30 * 60
result_expires = 86400
broker_transport_options = {"visibility_timeout": 60 * 60}
```

GPU cleanup:

```python
try:
    run_stage()
finally:
    del model
    del tensors
    gc.collect()
    torch.cuda.empty_cache()
    torch.cuda.ipc_collect()
```

주의사항:

- `torch.cuda.empty_cache()`는 살아 있는 tensor 메모리를 해제하지 않는다. 참조를 먼저 제거해야 한다.
- OOM이 발생한 프로세스는 같은 프로세스에서 계속 신뢰하지 말고 worker child 교체를 유도한다.
- 긴 Job보다 Redis visibility timeout이 짧으면 중복 실행 위험이 있다.
- Celery hard timeout은 cleanup 없이 프로세스가 죽을 수 있으므로 partial artifact 정리 Job이 필요하다.
- UVR, Demucs, RVC를 같은 프로세스에 오래 유지하면 CUDA fragment/OOM이 누적될 수 있다.

완료 조건:

- GPU worker가 queue별로 분리되어 있다.
- Job 종료 후 GPU memory allocated/reserved가 기록된다.
- 일정 작업 수 후 worker child가 재시작된다.

검증:

- 연속 3~10개 짧은 Job 실행 후 VRAM 증가 추세를 확인한다.
- OOM retry와 worker recycle을 테스트한다.

### G8 취소, 재시도, 타임아웃

할 일:

- 취소는 cooperative cancellation으로 구현한다.
- 단계 경계마다 DB의 `cancel_requested_at`을 확인한다.
- 재시도 가능한 실패와 불가능한 실패를 구분한다.
- timeout은 API, 제품 Job, Celery worker 세 층으로 관리한다.

재시도 가능:

- 일시적 DB/Redis/object storage 오류
- GPU OOM 후 segment/batch size 감소로 해결 가능한 경우
- 외부 저장소 다운로드 일시 실패

재시도 불가:

- 동의/권한 실패
- 모델 소유권 실패
- 파일 손상
- 지원하지 않는 오디오 포맷
- 정책 위반
- 데이터셋 품질 기준 미달

주의사항:

- Celery revoke만으로 실행 중 CUDA 작업이 안전하게 멈춘다고 가정하지 않는다.
- attempt별 출력 prefix를 분리해 중복 실행/부분 실행 충돌을 방지한다.
- 실패한 Job도 audit event와 diagnostic report를 남긴다.

완료 조건:

- cancel, retry, timeout 상태 전이가 문서화되고 구현된다.
- partial artifact cleanup 정책이 있다.

검증:

- queued 취소, running 취소, timeout, retry exhausted 케이스를 테스트한다.

### G9 품질 평가와 QC 자동화

할 일:

- separation QC, training QC, conversion QC를 분리한다.
- 자동 지표와 사용자 청취 평가를 함께 수집한다.

Separation QC:

- 필수 WAV 존재 여부
- duration/sample rate/channel 일치
- clipping
- residual RMS
- source ≈ vocal + instrumental 재합성 오차
- instrumental 내 vocal leakage score
- RVC 입력 적합성: 무음 비율, SNR 추정, reverb/chorus flag

Training QC:

- 총 데이터 길이
- 유효 보컬 길이
- 다중 화자 의심
- 반주 잔여
- clipping/노이즈
- f0 추출 실패율
- feature NaN 여부

Conversion QC:

- 목표 보이스 유사도
- source vocal f0와 converted vocal f0 correlation
- voiced 구간 f0 RMSE
- ASR 기반 가사 보존 CER/WER
- clipping/metallic artifact
- 자연스러움 MOS
- 사용자 A/B 선호

주의사항:

- 유사도만 높다고 성공이 아니다. 멜로디 보존, 발음 보존, 자연스러움, artifact가 함께 통과해야 한다.
- 자동 지표는 보조 도구다. Phase 1에서는 내부 청취 평가가 반드시 필요하다.

완료 조건:

- 각 Job은 report JSON을 생성한다.
- 실패/경고/품질 점수가 UI 또는 운영 콘솔에 표시 가능한 형태로 저장된다.

검증:

- 일부러 불량한 보컬 분리, 음정 튐, clipping 샘플로 QC 경고가 발생하는지 확인한다.

### G10 보안, 개인정보, 감사

할 일:

- 모든 업로드와 다운로드에 인증/인가를 적용한다.
- artifact URL은 추측 불가능하게 한다.
- Redis, DB, object storage 접근을 사설망/권한 기반으로 제한한다.
- 모든 권리 관련 행위를 audit event로 기록한다.

필수 audit event:

```text
consent.accepted
consent.withdraw_requested
voice_dataset.uploaded
voice_dataset.validated
voice_model.training_started
voice_model.training_completed
voice_model.disabled
source_audio.uploaded
separation.started
separation.completed
conversion.started
conversion.completed
artifact.downloaded
policy.denied
job.failed
job.cancelled
```

주의사항:

- content-type header만 믿지 말고 decoder/magic bytes로 검증한다.
- 파일 크기, 길이, job 수, tenant quota를 강제한다.
- stack trace, 내부 경로, 모델 파일명은 API 응답에 포함하지 않는다.
- AI 변환 보컬임을 표시하는 provenance/metadata/watermark 정책을 별도 검토한다.

완료 조건:

- 동의, 업로드, 학습, 변환, 다운로드, 삭제/철회가 감사 가능하다.
- 다른 사용자의 artifact에 접근할 수 없다.

검증:

- 권한 없는 artifact download가 실패한다.
- 동의 철회 모델로 변환 요청이 실패한다.

### G11 배포와 운영 Runbook

할 일:

- POC 로컬/단일 GPU 배포 구성을 만든다.
- Docker Compose GPU 실행 구성을 작성한다.
- GPU worker health check와 readiness 기준을 정의한다.
- 모델 weight와 CUDA/PyTorch/Demucs/RVC 버전을 lock한다.

권장 POC 구성:

```text
api: FastAPI + Uvicorn
redis: Celery broker/result backend
db: PostgreSQL
storage: local filesystem 또는 MinIO
worker-gpu-separation: Celery, CUDA, UVR/Demucs
worker-gpu-rvc: Celery, CUDA, RVC
worker-cpu: metadata, cleanup, report
```

주의사항:

- API pod와 GPU worker pod를 분리한다.
- Kubernetes에서는 GPU worker에 `nvidia.com/gpu: 1` limit을 둔다.
- worker shutdown 시 running Job 정리를 위해 grace period를 충분히 둔다.
- Demucs 저장소는 archived 상태이므로 패키지/모델 weight 버전을 고정한다.

완료 조건:

- `docker compose up` 기준 POC 구성 또는 배포 문서가 있다.
- worker 시작 시 GPU name, VRAM, CUDA availability, torch version, ffmpeg version을 기록한다.

검증:

- health endpoint가 API, Redis, DB, storage, worker 상태를 확인한다.
- GPU가 없는 환경에서는 GPU worker가 명확히 degraded/fail 상태를 보고한다.

### G12 검증 자동화

할 일:

- unit, integration, smoke, GPU E2E 테스트를 분리한다.
- 작은 fixture 오디오를 추가한다.
- 무거운 GPU 테스트는 명시 opt-in으로 둔다.

테스트 목록:

```text
unit
  audio metadata probe
  path normalization
  artifact checksum
  state transition
  policy gate
  option validation

integration
  upload -> artifact
  job create -> enqueue
  cancel queued job
  retry failed job
  download permission

audio pipeline
  ffmpeg normalize
  align_audio_assets
  phase_inversion_postprocess
  clipping detection
  report generation

gpu smoke
  5초 source separation
  작은 RVC inference
  VRAM cleanup measurement
```

주의사항:

- CI 기본 경로에서는 GPU가 없어도 통과해야 한다.
- GPU 테스트는 `RUN_GPU_TESTS=1` 같은 환경 변수로만 실행한다.
- 모델 weight가 없는 환경에서 테스트가 실패하지 않도록 mock adapter를 제공한다.

완료 조건:

- `./scripts/verify.sh`가 문서/비GPU 테스트를 통과한다.
- GPU smoke 테스트 실행 방법이 문서화된다.

## 인수 기준

- 고객 요구가 RVC 기반 Vocal To Voice로 반영되어 있다.
- FastAPI는 긴 GPU 작업을 직접 실행하지 않고 Job만 생성한다.
- Celery GPU worker가 학습, 분리, 변환을 비동기로 처리한다.
- UVR+Demucs Pipeline C가 RVC 입력용 보컬 stem을 생성한다.
- RVC 학습이 weight와 retrieval index를 생성한다.
- RVC 변환이 원본 보컬의 멜로디/타이밍을 유지하며 목표 보이스 음색으로 변환한다.
- 모든 artifact는 사용자, 동의, 모델, 입력 오디오, Job, 결과물로 추적 가능하다.
- 권리/동의/정책 실패 시 학습, 변환, 다운로드가 차단된다.
- VRAM cleanup, worker recycle, timeout, retry, cancel 정책이 문서화되어 있다.
- 품질 평가와 실패 진단 report가 생성된다.

## 구현 계획

권장 구현 순서:

1. G0 문서 기준 확정
2. G1 API/Job/Artifact/Audit 데이터 모델 설계
3. G7 Celery/Redis/GPU worker skeleton
4. G4 Vocal Preparation Engine mock -> 실제 UVR/Demucs adapter
5. G3 RVC Training Engine adapter
6. G5 RVC Conversion Engine adapter
7. G6 Mix & Export Engine
8. G2 Policy/Consent gate 전면 적용
9. G8 Cancel/Retry/Timeout
10. G9 QC report
11. G10 Security/Audit hardening
12. G11 Deploy/runbook
13. G12 Verification automation

초기 구현에서는 실제 모델 호출 전 `MockModelRuntime`을 먼저 만든다. API, Job 상태, artifact 저장, 권한, 취소/재시도 흐름이 안정된 뒤 GPU runtime을 연결한다.

## 검증

문서 검증:

```bash
rg -n "RVC|Demucs|UVR|보컬 변환" planning/*.md
rg -n "RVC|Demucs|UVR|Celery|GPU" docs/exec-plans/active/0003-vocal-to-voice-backend.md
```

향후 코드 검증:

```bash
./scripts/verify.sh
pytest
RUN_GPU_TESTS=1 pytest backend/tests/gpu
```

GPU 운영 검증:

- 5초 오디오 separation 성공
- 5초 vocal conversion 성공
- Job 종료 후 `torch.cuda.memory_allocated()` 감소 확인
- 연속 Job 실행 후 VRAM 증가 추세가 허용 범위인지 확인
- OOM retry와 worker child recycle 동작 확인

## 결정 기록

- 제품 기준은 RVC 기반 Singing Voice Conversion이다.
- FastAPI `BackgroundTasks`를 GPU 작업에 사용하지 않는다.
- DB를 제품 상태의 기준 저장소로 둔다.
- Redis/Celery result backend는 실행 보조로만 사용한다.
- GPU worker concurrency는 GPU 1장당 1부터 시작한다.
- `worker_prefetch_multiplier=1`로 시작한다.
- `worker_max_tasks_per_child=1`로 시작하고 실측 후 완화한다.
- UVR/Demucs/RVC runtime은 adapter 뒤에 격리한다.
- Demucs는 버전과 모델 weight를 고정한다.
- 중간 오디오 산출물은 WAV float32 또는 24-bit를 기본으로 한다.

## 위험

- RVC 학습은 GPU 의존도가 높아 로컬 CPU-only 환경에서는 현실적이지 않다.
- 보이스 학습 데이터의 권리 동의가 불명확하면 제품 리스크가 매우 크다.
- 원본 노래 업로드 권리와 변환 결과 사용 권리가 별도로 필요하다.
- UVR와 Demucs 결과를 잘못 합치면 phase 문제, comb filtering, transient 손상이 발생할 수 있다.
- `source - vocal` phase inversion은 sample alignment가 깨지면 오히려 결과를 망친다.
- Demucs 저장소가 archived 상태이므로 장기 유지보수 리스크가 있다.
- Celery hard timeout은 cleanup 없이 프로세스를 죽일 수 있어 partial artifact 정리 누락 위험이 있다.
- Redis visibility timeout 오설정 시 긴 Job이 중복 실행될 수 있다.
- `torch.cuda.empty_cache()`만으로 VRAM 누수가 해결된다고 가정하면 안 된다.
- 자동 품질 지표만으로 결과 품질을 판단하면 실제 청취 품질과 어긋날 수 있다.
