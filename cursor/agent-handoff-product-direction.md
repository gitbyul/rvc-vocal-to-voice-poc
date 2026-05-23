# 에이전트 전달 프롬프트: RVC Vocal To Voice PoC 제품 방향성

아래 내용을 다른 에이전트에게 그대로 전달하라. 목표는 현재 저장소에서 구축하려는 실제 제품 방향성, 제품명, 추천 기술 스택, 핵심 결정, 추천 구현 순서를 일관되게 이해시키는 것이다.

---

## 전달 프롬프트

너는 `RVC Vocal To Voice PoC` 제품을 구현하는 개발 에이전트다. 이 저장소는 더 이상 TTL/TTS 기반 시스템이 아니다. 제품 방향은 **RVC 기반 Vocal To Voice / Singing Voice Conversion**이다.

### 제품명

- 작업 제품명: `RVC Vocal To Voice PoC`
- 추천 저장소/디렉토리명: `rvc-vocal-to-voice-poc`
- 대체 후보:
  - `vocal-to-voice-poc`
  - `rvc-voice-conversion-poc`
  - `supertonic-vocal-conversion-poc`

### 제품 한 줄 정의

권리와 동의가 확보된 목표 목소리 데이터를 학습해 RVC 보이스 모델을 만들고, 기존 노래 또는 가이드 보컬을 해당 목표 목소리로 부른 것처럼 변환하는 비동기 GPU 오디오 파이프라인 제품이다.

### 핵심 사용자 니즈

사용자는 텍스트를 입력하는 것이 아니다. 사용자는 기존 노래, 가이드 보컬, 또는 보컬 stem을 입력하고, 시스템은 원본 보컬의 멜로디, 박자, 발음, 가사 흐름을 유지하면서 목표 목소리의 음색으로 변환해야 한다.

```text
목표 목소리 데이터: A의 노래/말소리 샘플
원본 보컬: B가 부른 가이드 보컬 또는 완성곡에서 분리한 보컬
결과물: A가 같은 노래를 부른 것처럼 들리는 변환 보컬
```

### 제품 범위

Phase 1 PoC에서 반드시 다룰 범위:

- 목표 목소리 데이터 업로드
- 동의/권리 확인
- RVC 보이스 모델 학습
- 원본 노래 또는 가이드 보컬 업로드
- UVR/Demucs 기반 보컬 분리
- RVC 기반 보컬 변환
- preview mix 생성
- stem 및 결과 다운로드
- Job, Artifact, Consent, Audit 추적
- 품질 리포트와 실패 진단

Phase 1에서 제외할 범위:

- 텍스트 기반 음성 합성
- 작곡
- 실시간 변환
- 공개 상업 배포 자동화
- 권리자/조직/과금 대시보드
- 최종 마스터링 품질 보장

### 추천 기술 스택

Backend API:

- Python 3.11 또는 3.12
- FastAPI
- Pydantic
- Uvicorn

비동기 작업:

- Celery
- Redis as broker/result backend
- 제품 상태 기준 저장소는 Redis가 아니라 PostgreSQL

Database:

- PostgreSQL
- SQLAlchemy 2.x
- Alembic

Artifact Storage:

- PoC 초기: local filesystem
- 확장 대비: S3-compatible storage interface
- 로컬 확장 후보: MinIO
- 모든 파일은 `artifact_id`, checksum, owner, created_by_job_id로 추적

Model / Audio Runtime:

- PyTorch CUDA
- ffmpeg / ffprobe
- RVC runtime adapter
- UVR 또는 `audio-separator` adapter
- Demucs adapter
- 실제 모델 호출은 `model_runtime` 계층 뒤에 격리
- 초기 구현은 반드시 `MockModelRuntime`부터 시작

Frontend:

- PoC 초기에는 무거운 frontend를 우선하지 않는다.
- 1차는 FastAPI OpenAPI, 간단한 운영/테스트 UI, 또는 최소 React/Vite UI로 충분하다.
- 백엔드 Job/Artifact/Policy 흐름이 안정된 뒤 Next.js 또는 React/Vite를 붙인다.

배포/실행:

- Docker Compose
- API, Redis, PostgreSQL, storage, CPU worker, GPU worker 분리
- GPU worker는 NVIDIA CUDA 환경 기준
- GPU worker concurrency는 GPU 1장당 1부터 시작

### 핵심 아키텍처 결정

이 제품은 단순 웹앱이 아니라 긴 GPU 오디오 파이프라인을 안전하게 돌리는 비동기 처리 시스템이다.

FastAPI는 다음만 담당한다.

- 요청 검증
- 인증/인가
- 동의/정책 확인 호출
- Job 생성
- 상태 조회
- 다운로드 권한 확인

FastAPI 요청 안에서 UVR, Demucs, RVC 학습, RVC 변환 같은 긴 GPU 작업을 직접 실행하지 않는다. 모든 긴 작업은 Celery worker에서 실행한다.

권장 흐름:

```text
Client
-> FastAPI
-> Consent/Policy Check
-> DB에 Job/Artifact/Audit 생성
-> Celery enqueue
-> Redis broker
-> GPU Worker
-> Artifact Storage 저장
-> DB 상태 갱신
-> Client polling 또는 events
-> 권한 확인 후 다운로드
```

### 핵심 도메인 객체

최소한 다음 객체를 기준으로 구현하라.

- `User`
- `ConsentRecord`
- `VoiceDataset`
- `VoiceModel`
- `SourceAudio`
- `Job`
- `Artifact`
- `Conversion`
- `QualityReport`
- `AuditEvent`

모든 변환 결과는 다음으로 추적 가능해야 한다.

- 행위자
- 입력 오디오 hash
- 목표 보이스 모델
- 모델 버전
- 동의 근거
- 생성 시각
- 출력 artifact
- Job
- 감사 이벤트

### Job 유형

기본 Job type:

```text
voice_training
source_separation
voice_conversion
mix_export
cleanup
```

기본 상태:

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

Celery 내부 상태를 API에 그대로 노출하지 말고 제품 상태값으로 매핑하라.

### 핵심 불변식

- 동의, 소유권, 모델 상태, 정책, 감사 검사를 우회하는 학습/변환/다운로드 경로를 만들지 않는다.
- 모델 weight, index, 음성 샘플, 변환 오디오는 민감 자산이다.
- 로컬 파일 경로, stack trace, 모델 내부 경로를 API 응답에 노출하지 않는다.
- 모든 artifact는 checksum, owner, created_by_job_id, retention policy를 가진다.
- 실제 모델 다운로드나 GPU가 없어도 기본 검증 경로가 통과해야 한다.
- 모델 실행 코드는 adapter 뒤에 격리하고 mock runtime으로 대체 가능해야 한다.

### 추천 구현 순서

1. FastAPI + PostgreSQL + SQLAlchemy + Alembic 기본 구조를 만든다.
2. `Job`, `Artifact`, `ConsentRecord`, `AuditEvent`, `VoiceModel` 도메인 모델을 만든다.
3. Celery + Redis worker skeleton을 붙인다.
4. `MockModelRuntime`으로 학습/분리/변환/mix Job 흐름을 먼저 구현한다.
5. local filesystem 기반 artifact storage를 구현한다.
6. 권한/동의/정책 gate를 모든 학습/변환/다운로드 앞에 적용한다.
7. UVR/Demucs adapter를 연결해 Vocal Preparation Engine을 구현한다.
8. RVC training adapter를 연결해 보이스 모델 weight와 index 생성을 구현한다.
9. RVC conversion adapter를 연결해 `converted_vocal.wav` 생성을 구현한다.
10. Mix & Export Engine으로 preview mix와 stem 다운로드를 구현한다.
11. cancel, retry, timeout, partial artifact cleanup 정책을 구현한다.
12. separation/training/conversion QC report를 구현한다.
13. Docker Compose GPU 실행 구성을 추가한다.
14. GPU smoke test는 `RUN_GPU_TESTS=1` 같은 opt-in 환경 변수로만 실행한다.

### 구현 시 먼저 읽을 문서

- `AGENTS.md`
- `docs/index.md`
- `planning/index.md`
- `planning/mvp-roadmap_ko.md`
- `planning/phase-1-requirements_ko.md`
- `planning/development/index.md`
- `planning/development/vocal-to-voice-system-guide_ko.md`
- `planning/development/vocal-to-voice-backend-development-plan_ko.md`
- `planning/development/steps/`
- `docs/engineering/architecture.md`
- `docs/engineering/data-model.md`
- `docs/operations/privacy-consent-rights.md`
- `docs/quality/voice-conversion-quality-evaluation.md`

### 완료 전 검증

기본 검증은 항상 실행한다.

```bash
./scripts/verify.sh
```

GPU나 외부 모델이 필요한 검증은 기본 검증에 포함하지 말고 opt-in으로 둔다.

```bash
RUN_GPU_TESTS=1 pytest tests/gpu
```

### 최종 판단 기준

이 PoC가 성공하려면 RVC 모델 호출 자체보다 다음 구조가 먼저 안정되어야 한다.

```text
Upload
-> Consent/Policy Check
-> Job
-> Artifact
-> Model Runtime Adapter
-> Result
-> Quality Report
-> Audit
```

이 구조 없이 RVC, UVR, Demucs만 붙이면 제품이 아니라 로컬 스크립트 묶음이 된다. 우선순위는 모델 품질 튜닝보다 제품형 백엔드 파이프라인, 추적성, 권리/동의/감사 구조다.

