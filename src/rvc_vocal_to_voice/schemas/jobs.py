from pydantic import BaseModel


class JobReference(BaseModel):
    job_id: str
    status: str
