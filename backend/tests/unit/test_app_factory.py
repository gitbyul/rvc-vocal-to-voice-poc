from rvc_vocal_to_voice.app_factory import create_app
from rvc_vocal_to_voice.core.config import Settings


def test_create_app_uses_injected_settings():
    settings = Settings(app_name="Test App", api_prefix="/test-api", environment="test")

    app = create_app(settings=settings)

    assert app.title == "Test App"
    assert app.state.settings is settings
    assert any(route.path == "/test-api/v1/health" for route in app.routes)
