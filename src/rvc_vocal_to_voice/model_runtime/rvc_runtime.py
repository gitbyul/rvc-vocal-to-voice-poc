from dataclasses import dataclass


@dataclass(frozen=True)
class ConversionRequest:
    model_id: str
    input_artifact_id: str
    transpose: int = 0
    index_rate: float = 0.75


@dataclass(frozen=True)
class ConversionResult:
    converted_artifact_id: str


class FakeRvcRuntime:
    def convert(self, request: ConversionRequest) -> ConversionResult:
        return ConversionResult(converted_artifact_id=f"fake-converted-{request.input_artifact_id}")
