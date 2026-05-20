# 로컬 개발

## 애플리케이션 실행

기준 구현 애플리케이션은 아직 없다. 신규 구조가 생기면 이 문서에 설치, 실행, 샘플 요청 또는 명령 실행 방법을 추가한다.

## 모델 런타임

향후 TTL 모델 런타임을 붙일 때는 실제 모델 다운로드가 기본 검증 경로에 포함되지 않게 한다. 모델 저장소, 다운로드 방식, 실행 환경은 아직 정하지 않았다.

에이전트는 기본 검증에 실제 모델 다운로드를 요구하면 안 된다. 코드베이스가 커지면 모델 실행 경계를 분리해 대체 구현으로 검증할 수 있게 한다.

## 하네스 검증

다음을 실행한다.

```bash
./scripts/verify.sh
```

현재 하네스 검증 스크립트는 Python으로 작성되어 있다. 이는 제품 구현 기술 결정이 아니라 저장소 검증 도구 구현 방식이다.

## Git hook 설치

커밋 자동화 하네스를 로컬 Git hook으로 설치하려면 다음을 실행한다.

```bash
./scripts/install_git_hooks.sh
```

설치 후 커밋 전에는 활성 실행 계획과 기본 검증을 확인하고, 커밋 메시지는 Conventional Commits와 한국어 규칙을 검사한다.

설치 상태를 확인하려면 다음을 실행한다.

```bash
python3 scripts/check_git_hooks.py --installed
```

## 작업 worktree 생성

`main` 직접 작업을 피하려면 다음 명령으로 별도 worktree를 만든다.

```bash
./scripts/create_worktree.sh feat/rvc-upload
```
