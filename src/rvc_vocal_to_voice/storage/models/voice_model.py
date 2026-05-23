from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from rvc_vocal_to_voice.storage.models.base import Base, TimestampMixin


class VoiceModel(TimestampMixin, Base):
    __tablename__ = "voice_models"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    owner_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    dataset_id: Mapped[str] = mapped_column(ForeignKey("voice_datasets.id"), nullable=False)
    training_job_id: Mapped[str | None] = mapped_column(ForeignKey("jobs.id"))
    consent_id: Mapped[str] = mapped_column(ForeignKey("consents.id"), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    checkpoint_artifact_id: Mapped[str | None] = mapped_column(String(64))
    index_artifact_id: Mapped[str | None] = mapped_column(String(64))
