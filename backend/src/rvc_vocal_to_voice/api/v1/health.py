from fastapi import APIRouter

from rvc_vocal_to_voice.api.dependencies import SettingsDependency
from rvc_vocal_to_voice.schemas.common import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check(settings: SettingsDependency) -> HealthResponse:
    return HealthResponse(status="ok", environment=settings.environment)
