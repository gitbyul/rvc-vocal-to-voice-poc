# G10 보안, 개인정보, 감사

## 목표

업로드, 학습, 변환, 다운로드, 삭제/철회가 인증/인가와 audit event로 추적되도록 한다.

## 작업 범위

- 모든 업로드와 다운로드에 인증/인가를 적용한다.
- artifact URL은 추측 불가능하게 한다.
- Redis, DB, object storage 접근을 사설망/권한 기반으로 제한한다.
- 권리 관련 행위를 audit event로 기록한다.

## 필수 audit event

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

## 완료 조건

- 동의, 업로드, 학습, 변환, 다운로드, 삭제/철회가 감사 가능하다.
- 다른 사용자의 artifact에 접근할 수 없다.
- stack trace, 내부 경로, 모델 파일명은 API 응답에 포함되지 않는다.

## 검증

```bash
./scripts/verify.sh
```

- 권한 없는 artifact download가 실패한다.
- 동의 철회 모델로 변환 요청이 실패한다.

