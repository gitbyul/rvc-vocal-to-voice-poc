from pydantic import BaseModel


class VoiceModelReference(BaseModel):
    model_id: str
    status: str
