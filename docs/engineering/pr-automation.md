# PR 하네스와 원격 리뷰 자동화

이 문서는 원격 저장소에서 리뷰와 병합을 자동화하기 위한 하네스 기준을 정의한다. 로컬 커밋 하네스가 우회될 수 있으므로, 최종 강제는 원격 PR 정책과 required checks에서 수행한다.

## 목표

- 검증이 통과한 작업 브랜치만 PR로 올린다.
- PR 생성 시 독립 테스트 담당 기록을 확인한다.
- 리뷰어를 자동으로 지정할 수 있게 한다.
- required checks가 통과한 PR만 스쿼시 머지한다.
- 병합 후 작업 브랜치를 정리한다.

## PR 생성

GitHub CLI가 있는 환경에서는 다음 명령을 사용한다.

```bash
./scripts/open_pr.sh main
```

리뷰어 지정:

```bash
HARNESS_REVIEWERS="reviewer1,reviewer2" ./scripts/open_pr.sh main
```

스크립트는 다음을 확인한다.

- 현재 브랜치가 base 브랜치가 아닌지
- worktree가 깨끗한지
- `./scripts/verify.sh` 통과
- PR 범위에 `docs/exec-plans/completed/*.md` 실행 계획이 포함되어 있는지
- PR 범위에 `docs/exec-plans/active/*.md`가 남아 있지 않은지
- 독립 테스트 handoff 통과
- 원격 브랜치 push
- draft PR 생성

계획 문서가 없는 PR은 최종 거절한다. 로컬 커밋 단계에서 우회했더라도 PR 단계의 `Validate PR execution plan` check가 실패한다.

## 스쿼시 머지

required checks와 리뷰가 통과한 PR은 다음 명령으로 스쿼시 머지한다.

```bash
./scripts/squash_merge_pr.sh <pr-number>
```

현재 스크립트는 GitHub가 보고하는 merge state를 확인한 뒤 `gh pr merge --squash --delete-branch`를 실행한다.

## 원격 저장소 보호 규칙

GitHub 저장소에는 다음 설정이 필요하다.

- `main` 직접 push 금지
- PR 필수
- required status checks: `verify`
- required status checks: `Validate PR execution plan`
- required status checks: `Validate independent test handoff`
- stale approval dismissal
- squash merge만 허용
- branch deletion 허용
- secret scanning 활성화

## 한계

- GitHub CLI와 원격 저장소 권한이 필요하다.
- 리뷰어 자동 할당은 `HARNESS_REVIEWERS` 또는 CODEOWNERS 정책이 필요하다.
- 세부 branch protection 설정은 GitHub UI 또는 별도 관리자 스크립트에서 확정해야 한다.
