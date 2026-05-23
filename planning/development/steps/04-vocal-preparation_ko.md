# G4 Vocal Preparation Engine

## 목표

원본 노래를 RVC 입력용 `main_vocal.wav`와 반주/stem 산출물로 분리한다.

## 작업 범위

- `audio-separator`를 통해 UVR 모델을 headless 실행한다.
- Demucs를 CLI 또는 Python API로 실행한다.
- sample alignment, phase inversion 후보, stem 재합성, QC report를 생성한다.

## 권장 작업 디렉터리

```text
runs/{job_id}/
  input/
  uvr_main/
  demucs_stems/
  postprocess/
  qc/
```

## Pipeline C

- Stage 1: source.wav를 UVR/MDX 계열 모델로 `vocals.wav`, `instrumental.wav`로 분리한다.
- Stage 2: UVR `instrumental.wav`를 Demucs로 `drums.wav`, `bass.wav`, `other.wav`, `vocals.wav`로 분리한다.
- Stage 3: 모든 WAV를 source 길이에 맞추고 `separation_report.json`을 생성한다.

## 완료 조건

- 완성곡 입력에서 `main_vocal.wav`, `instrumental_final.wav`, `drums.wav`, `bass.wav`, `other.wav`, `separation_report.json`이 생성된다.
- 모든 output duration이 source와 정렬된다.
- 보컬 누수와 clipping 경고가 report에 남는다.

## 검증

```bash
./scripts/verify.sh
```

- mp3, wav, mono, stereo, 손상 파일, 긴 파일, 보컬이 없는 파일을 테스트한다.
- CUDA OOM mock 또는 작은 segment fallback을 테스트한다.

