# 테스트 전략

## 우선순위

1. 하네스 자체는 모델 다운로드 없이 실행 가능하게 유지한다.
2. 코드 변경에는 구현 담당과 다른 테스트 담당을 둔다.
3. 선택한 인터페이스 방식에 맞는 기본 동작 검증을 추가한다.
4. 동의, 정책, 감사, 추적성, 모델 상태 계층이 도입되면 애플리케이션 계층 테스트를 추가한다.
5. 모델 런타임 통합 테스트는 제품 워크플로 테스트와 분리한다.
6. 오디오 품질 평가는 단위 테스트의 대체물이 아니라 측정 가능한 제품 워크플로로 다룬다.

## 현재 검사

- `python3 scripts/validate_docs.py`
- `python3 scripts/check_development_docs.py`
- `python3 scripts/guard_architecture.py`
- `python3 scripts/check_exec_plans.py`
- `python3 scripts/check_git_hooks.py`
- `python3 scripts/check_artifacts.py`
- `python3 scripts/check_secrets.py`
- `python3 scripts/check_pr_plan.py --base main --branch <작업-브랜치>`
- `python3 scripts/check_test_handoff.py --base main --branch <작업-브랜치>`
- `python3 -m py_compile scripts/check_commit_message.py scripts/check_commit_ready.py scripts/check_git_hooks.py scripts/check_development_docs.py`
- `find backend/src backend/tests backend/alembic -name '*.py' -print0 | xargs -0 python3 -m py_compile`
- `cd backend && python3 -m pytest`

커밋 시 추가로 실행되는 검사:

- `python3 scripts/check_commit_message.py <message-file>`
- `python3 scripts/check_commit_ready.py`
- `python3 scripts/check_git_hooks.py --installed`

## 필요한 테스트 커버리지 방향

1단계 기능 테스트는 다음을 포함해야 한다.

- 업로드, 학습, 보컬 변환 전에 동의가 필요한지
- 사용자 격리
- 모델 상태 게이트
- 실패한 학습과 보컬 변환에서 실패 사유가 보존되는지
- 성공 및 실패 경로의 감사 이벤트
- 변환 출력의 추적성
- 사용자에게 안전한 오류 메시지

기본 검증은 실제 모델 다운로드에 의존하지 않는다.

## 독립 테스트 담당

구현 에이전트가 자신의 구현에 맞춰 테스트를 약하게 작성하는 과신 위험을 줄이기 위해, 코드 변경은 다른 테스트 담당이 테스트를 작성하거나 보강한다.

실행 계획에는 다음을 기록한다.

- `구현 담당`
- `테스트 담당`
- `테스트 명령`
- `테스트 검증 결과`

자동 병합은 위 항목이 없거나 구현 담당과 테스트 담당이 같으면 실패한다.
