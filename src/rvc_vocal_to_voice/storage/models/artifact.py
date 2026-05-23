from sqlalchemy import JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from rvc_vocal_to_voice.storage.models.base import Base, TimestampMixin


class Artifact(TimestampMixin, Base):
    __tablename__ = "artifacts"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    owner_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    kind: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    uri: Mapped[str] = mapped_column(String(512), nullable=False)
    sha256: Mapped[str | None] = mapped_column(String(64))
    source_artifact_id: Mapped[str | None] = mapped_column(String(64))
    trace: Mapped[dict[str, object]] = mapped_column(JSON, default=dict, nullable=False)
