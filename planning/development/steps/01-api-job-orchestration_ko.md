# G1 API와 Job Orchestration 설계

## 목표

FastAPI는 요청 검증, 권한 확인, Job 생성, 상태 조회, 다운로드 권한 확인만 담당하고, 긴 작업은 Celery worker로 분리한다.

## 필수 API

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

## 작업 범위

- Job 생성은 `202 Accepted`를 반환하고 Celery task를 enqueue한다.
- idempotency key로 중복 업로드와 중복 변환 요청을 방지한다.
- 제품 DB를 Job 상태의 기준 저장소로 둔다.
- Celery result backend는 제품 DB 대체 수단으로 쓰지 않는다.

## 완료 조건

- OpenAPI schema 초안이 있다.
- Job 상태 전이표가 정의되어 있다.
- Job type별 입력 artifact와 출력 artifact가 정의되어 있다.

## 검증

```bash
./scripts/verify.sh
```

- 같은 idempotency key를 두 번 보내도 중복 Job이 생성되지 않아야 한다.
- 업로드, 학습, 분리, 변환, 다운로드가 artifact/job/audit로 추적되어야 한다.

