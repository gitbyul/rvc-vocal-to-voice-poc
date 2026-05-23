from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from rvc_vocal_to_voice.core.config import Settings, get_settings
from rvc_vocal_to_voice.core.database import get_db_session

SettingsDependency = Annotated[Settings, Depends(get_settings)]
DatabaseSessionDependency = Annotated[Session, Depends(get_db_session)]
