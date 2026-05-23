# G11 배포와 운영 Runbook

## 목표

POC 로컬/단일 GPU 배포 구성을 만들고 GPU worker health check와 readiness 기준을 정의한다.

## 권장 POC 구성

```text
api: FastAPI + Uvicorn
redis: Celery broker/result backend
db: PostgreSQL
storage: local filesystem 또는 MinIO
worker-gpu-separation: Celery, CUDA, UVR/Demucs
worker-gpu-rvc: Celery, CUDA, RVC
worker-cpu: metadata, cleanup, report
```

## 작업 범위

- Docker Compose GPU 실행 구성을 작성한다.
- 모델 weight와 CUDA/PyTorch/Demucs/RVC 버전을 lock한다.
- worker 시작 시 GPU name, VRAM, CUDA availability, torch version, ffmpeg version을 기록한다.
- API pod와 GPU worker pod를 분리한다.

## 완료 조건

- `docker compose up` 기준 POC 구성 또는 배포 문서가 있다.
- health endpoint가 API, Redis, DB, storage, worker 상태를 확인한다.
- GPU가 없는 환경에서는 GPU worker가 명확히 degraded/fail 상태를 보고한다.

## 검증

```bash
./scripts/verify.sh
```

