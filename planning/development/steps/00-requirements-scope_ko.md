# G0 요구사항 재정의 및 범위 고정

## 목표

RVC/Singing Voice Conversion 기준으로 Phase 1 개발 범위를 고정한다. 중심 흐름은 `원본 보컬 -> 목표 목소리 보컬`이며, UVR+Demucs는 RVC 앞단의 Vocal Preparation Engine으로 둔다.

## 작업 범위

- `planning/**` 문서가 RVC 기반 Vocal To Voice 기준을 따르도록 정리한다.
- RVC 학습, 보컬 분리, 보컬 변환, 믹스/다운로드를 별도 Job으로 나눈다.
- 작곡, 실시간 변환, 범용 TTS를 Phase 1 범위에서 제외한다.

## 완료 조건

- 최신 기획 문서와 폐기 문서가 섞여 있지 않다.
- Phase 1 범위와 제외 범위가 명확하다.
- 원본 노래 업로드 권리와 목표 보이스 학습 동의가 별도로 정의되어 있다.

## 검증

```bash
rg -n "RVC|Demucs|UVR|보컬 변환" planning/*.md planning/development/*.md
./scripts/verify.sh
```

