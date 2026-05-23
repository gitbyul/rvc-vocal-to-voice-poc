from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from rvc_vocal_to_voice.storage.models.base import Base, TimestampMixin


class VoiceDataset(TimestampMixin, Base):
    __tablename__ = "voice_datasets"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    owner_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    consent_id: Mapped[str] = mapped_column(ForeignKey("consents.id"), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    total_duration_seconds: Mapped[float | None]
