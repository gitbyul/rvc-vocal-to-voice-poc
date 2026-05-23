# RVC Vocal To Voice POC

이 저장소는 RVC 기반 Vocal To Voice 학습 및 보컬 변환 시스템을 만들기 위한 POC 하네스와 제품 구현 골격을 함께 관리한다.

## 위치

- 제품 코드: `backend/`
- 하네스 검증: `./scripts/verify.sh`
- 기획 문서: `planning/`
- 엔지니어링 문서: `docs/`

## 기본 검증

```bash
./scripts/verify.sh
```

제품 코드만 확인할 때는 `backend/`를 기준으로 본다.

```bash
cd backend
python3 -m pytest
```
