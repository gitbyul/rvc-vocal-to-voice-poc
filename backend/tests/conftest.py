import pytest
from fastapi.testclient import TestClient

from rvc_vocal_to_voice.app_factory import create_app
from rvc_vocal_to_voice.core.config import Settings


@pytest.fixture
def test_settings(tmp_path) -> Settings:
    return Settings(
        environment="test",
        database_url="sqlite:///:memory:",
        storage_root=str(tmp_path / "storage"),
        model_runtime_mode="fake",
    )


@pytest.fixture
def client(test_settings: Settings):
    app = create_app(settings=test_settings)
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
