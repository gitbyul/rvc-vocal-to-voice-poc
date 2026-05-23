from pydantic import BaseModel


class VoiceDatasetReference(BaseModel):
    dataset_id: str
    owner_id: str
