from sqlalchemy import create_engine, inspect

from rvc_vocal_to_voice.storage.models import Base


def test_metadata_creates_core_traceability_tables():
    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(engine)

    table_names = set(inspect(engine).get_table_names())
    assert {
        "artifacts",
        "audit_events",
        "consents",
        "jobs",
        "voice_datasets",
        "voice_models",
    }.issubset(table_names)
