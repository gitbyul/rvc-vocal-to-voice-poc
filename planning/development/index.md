# Vocal To Voice 개발 문서 지도

이 디렉터리는 RVC 기반 Vocal To Voice 시스템의 개발 실행 문서를 관리한다. 큰 방향은 `../phase-1-requirements_ko.md`와 `../mvp-roadmap_ko.md`를 기준으로 하고, 실제 구현 작업은 `steps/`의 단위 문서에서 시작한다.

## 기준 문서

- `vocal-to-voice-system-guide_ko.md`: 제품/기술 구조를 설명하는 상세 안내 문서
- `vocal-to-voice-backend-development-plan_ko.md`: G0~G12 전체 백엔드 개발 계획 원문
- `steps/`: 작업 가능한 단위로 분리한 단계별 실행 문서

## 단계별 작업 문서

1. `steps/00-requirements-scope_ko.md`: 요구사항 재정의 및 범위 고정
2. `steps/01-api-job-orchestration_ko.md`: API와 Job Orchestration 설계
3. `steps/02-consent-policy-gates_ko.md`: 권리, 동의, 정책 게이트
4. `steps/03-voice-model-training_ko.md`: Voice Model Training Engine
5. `steps/04-vocal-preparation_ko.md`: Vocal Preparation Engine
6. `steps/05-rvc-voice-conversion_ko.md`: RVC Voice Conversion Engine
7. `steps/06-mix-export_ko.md`: Mix & Export Engine
8. `steps/07-celery-gpu-worker_ko.md`: Celery GPU Worker와 VRAM 관리
9. `steps/08-cancel-retry-timeout_ko.md`: 취소, 재시도, 타임아웃
10. `steps/09-quality-qc_ko.md`: 품질 평가와 QC 자동화
11. `steps/10-security-privacy-audit_ko.md`: 보안, 개인정보, 감사
12. `steps/11-deploy-runbook_ko.md`: 배포와 운영 Runbook
13. `steps/12-verification-automation_ko.md`: 검증 자동화

## 권장 진행 순서

초기 구현은 실제 모델 호출 전에 `MockModelRuntime`으로 API, Job, Artifact, 권한, 상태 전이를 먼저 안정화한다.

```text
G0 문서 기준 확정
-> G1 API/Job/Artifact/Audit 뼈대
-> G7 Celery/Redis/GPU worker skeleton
-> G4 Vocal Preparation mock 및 adapter
-> G3 RVC Training adapter
-> G5 RVC Conversion adapter
-> G6 Mix & Export
-> G2 Policy/Consent gate 전면 적용
-> G8 Cancel/Retry/Timeout
-> G9 QC report
-> G10 Security/Audit hardening
-> G11 Deploy/runbook
-> G12 Verification automation
```

## 공통 작업 규칙

- 모든 작업은 동의, 소유권, 모델 상태, 정책, 감사 추적을 우회하지 않는다.
- 긴 GPU 작업은 FastAPI 요청 안에서 실행하지 않고 Job과 worker로 분리한다.
- 모든 파일 산출물은 Artifact로 저장하고 checksum, 생성 Job, 권한 정보를 연결한다.
- 구현 단위가 인터페이스, 정책, 검증 방식을 바꾸면 `docs/`의 대응 문서도 같은 변경에서 갱신한다.

