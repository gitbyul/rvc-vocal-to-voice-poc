from fastapi import FastAPI

from rvc_vocal_to_voice.api.router import api_router
from rvc_vocal_to_voice.core.config import Settings, get_settings
from rvc_vocal_to_voice.core.lifespan import lifespan


def create_app(settings: Settings | None = None) -> FastAPI:
    resolved_settings = settings or get_settings()
    app = FastAPI(title=resolved_settings.app_name, lifespan=lifespan)
    app.state.settings = resolved_settings
    if settings is not None:
        app.dependency_overrides[get_settings] = lambda: resolved_settings
    app.include_router(api_router, prefix=resolved_settings.api_prefix)
    return app
