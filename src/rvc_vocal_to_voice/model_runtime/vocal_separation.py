from dataclasses import dataclass


@dataclass(frozen=True)
class SeparationResult:
    vocal_artifact_id: str
    instrumental_artifact_id: str


class FakeVocalSeparationRuntime:
    def separate(self, input_artifact_id: str) -> SeparationResult:
        return SeparationResult(
            vocal_artifact_id=f"fake-vocal-{input_artifact_id}",
            instrumental_artifact_id=f"fake-instrumental-{input_artifact_id}",
        )
