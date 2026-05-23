# G7 Celery GPU Worker와 VRAM 관리

## 목표

CPU worker와 GPU worker queue를 분리하고 GPU 작업 후 VRAM cleanup과 worker recycle을 적용한다.

## 작업 범위

- GPU worker concurrency는 GPU 1장당 1부터 시작한다.
- Celery prefetch를 1로 제한한다.
- UVR, Demucs, RVC 작업을 queue별로 분리한다.
- 작업 종료 후 GPU memory allocated/reserved를 기록한다.

## 권장 Celery 설정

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

## 완료 조건

- GPU worker가 queue별로 분리되어 있다.
- Job 종료 후 GPU memory allocated/reserved가 기록된다.
- 일정 작업 수 후 worker child가 재시작된다.

## 검증

```bash
./scripts/verify.sh
```

- 연속 3~10개 짧은 Job 실행 후 VRAM 증가 추세를 확인한다.
- OOM retry와 worker recycle을 테스트한다.

