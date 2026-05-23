from pydantic import BaseModel


class QualityFeedbackReference(BaseModel):
    feedback_id: str
    conversion_job_id: str
