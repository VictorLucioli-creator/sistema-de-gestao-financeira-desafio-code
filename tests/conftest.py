import pytest
from sqlalchemy import create_engine

from app.database import Base, SessionLocal
from app.models.transacao import Transacao  # noqa: F401


@pytest.fixture(autouse=True)
def banco_de_teste(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'teste.db'}")
    Base.metadata.create_all(engine)
    SessionLocal.configure(bind=engine)
    yield
    engine.dispose()
    