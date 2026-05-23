# G6 Mix & Export Engine

## 목표

변환된 보컬과 반주를 합쳐 preview mix를 만들고 다운로드 가능한 stem 세트를 구성한다.

## 작업 범위

- `converted_vocal.wav`와 `instrumental_final.wav`를 합쳐 `preview_mix.wav`를 만든다.
- clipping 방지와 loudness normalization을 적용한다.
- 결과물 다운로드 전에 권한과 사용 정책을 확인한다.

## 산출물

```text
converted_vocal.wav
instrumental_final.wav
preview_mix.wav
drums.wav
bass.wav
other.wav
conversion_report.json
```

## 완료 조건

- preview mix와 stem 다운로드 artifact가 생성된다.
- 각 artifact에 checksum, duration, sample rate, channel 정보가 기록된다.
- 어떤 모델과 어떤 입력으로 만들어진 결과인지 추적 가능하다.

## 검증

```bash
./scripts/verify.sh
```

- preview mix peak가 0 dBFS를 넘지 않아야 한다.
- 다운로드 권한 없는 사용자는 artifact에 접근할 수 없어야 한다.

