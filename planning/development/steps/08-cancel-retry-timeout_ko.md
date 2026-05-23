# G8 취소, 재시도, 타임아웃

## 목표

긴 GPU Job에 대해 cooperative cancellation, 재시도 정책, timeout 상태 전이를 구현한다.

## 작업 범위

- 단계 경계마다 DB의 `cancel_requested_at`을 확인한다.
- 재시도 가능한 실패와 불가능한 실패를 구분한다.
- timeout은 API, 제품 Job, Celery worker 세 층으로 관리한다.
- attempt별 출력 prefix를 분리해 중복 실행과 부분 실행 충돌을 방지한다.

## 재시도 가능

- 일시적 DB/Redis/object storage 오류
- GPU OOM 후 segment/batch size 감소로 해결 가능한 경우
- 외부 저장소 다운로드 일시 실패

## 재시도 불가

- 동의/권한 실패
- 모델 소유권 실패
- 파일 손상
- 지원하지 않는 오디오 포맷
- 정책 위반
- 데이터셋 품질 기준 미달

## 완료 조건

- cancel, retry, timeout 상태 전이가 문서화되고 구현된다.
- partial artifact cleanup 정책이 있다.
- 실패한 Job도 audit event와 diagnostic report를 남긴다.

## 검증

```bash
./scripts/verify.sh
```

- queued 취소, running 취소, timeout, retry exhausted 케이스를 테스트한다.

