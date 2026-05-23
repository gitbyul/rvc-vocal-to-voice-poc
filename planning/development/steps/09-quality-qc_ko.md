# G9 품질 평가와 QC 자동화

## 목표

separation QC, training QC, conversion QC를 분리하고 자동 지표와 사용자 청취 평가를 함께 수집한다.

## Separation QC

- 필수 WAV 존재 여부
- duration/sample rate/channel 일치
- clipping
- residual RMS
- source와 vocal/instrumental 재합성 오차
- instrumental 내 vocal leakage score
- RVC 입력 적합성

## Training QC

- 총 데이터 길이
- 유효 보컬 길이
- 다중 화자 의심
- 반주 잔여
- clipping/노이즈
- f0 추출 실패율
- feature NaN 여부

## Conversion QC

- 목표 보이스 유사도
- source vocal f0와 converted vocal f0 correlation
- voiced 구간 f0 RMSE
- ASR 기반 가사 보존 CER/WER
- clipping/metallic artifact
- 자연스러움 MOS
- 사용자 A/B 선호

## 완료 조건

- 각 Job은 report JSON을 생성한다.
- 실패/경고/품질 점수가 UI 또는 운영 콘솔에 표시 가능한 형태로 저장된다.
- Phase 1에서는 내부 청취 평가가 반드시 포함된다.

## 검증

```bash
./scripts/verify.sh
```

- 불량한 보컬 분리, 음정 튐, clipping 샘플로 QC 경고가 발생하는지 확인한다.

