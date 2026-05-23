from pydantic import BaseModel


class AudioArtifactReference(BaseModel):
    artifact_id: str
    kind: str
