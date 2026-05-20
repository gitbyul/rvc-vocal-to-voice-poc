# ADR-0006 bootstrap으로 Git hook 바인딩

## 상태

채택

## 배경

새 환경에서 저장소를 clone한 뒤 hook 설치를 잊으면 로컬 커밋 하네스가 작동하지 않는다. 제품 기술 스택이 아직 정해지지 않았기 때문에 특정 의존성 도구에 hook 설치를 묶기는 이르다.

## 결정

`scripts/bootstrap.sh`를 표준 온보딩 명령으로 사용한다. 이 스크립트는 `core.hooksPath=githooks`를 설정하고 기본 하네스 검증을 실행한다.

## 결과

- hook 파일 복사 방식보다 drift가 줄어든다.
- 기술 스택 미정 상태에서도 새 환경 온보딩을 자동화할 수 있다.
- 향후 Poetry, pre-commit, Husky 같은 도구를 채택하면 bootstrap에서 해당 도구 설치 흐름으로 연결한다.

## 대안

- Husky 사용: Node 생태계를 전제하므로 보류했다.
- pre-commit 사용: Python 도구 의존성을 전제하므로 제품 기술 결정 이후 재검토한다.
