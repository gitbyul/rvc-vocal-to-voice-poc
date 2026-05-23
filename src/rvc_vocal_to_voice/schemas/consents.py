from pydantic import BaseModel


class ConsentReference(BaseModel):
    consent_id: str
    policy_version: str
