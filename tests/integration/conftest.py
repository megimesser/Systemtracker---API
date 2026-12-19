import pytest
from Datenbank.db import DATABASE_URL, engine, verbindungs_test, SessionLocal, get_db, Base


"""g
export DB_BIND_IP=127.0.0.1
export DATABASE_HOST=localhost
docker compose up -d --wait
python -m pytest tests/integration -v
"""



@pytest.fixture
def test_db():
    if engine.url.host not in ("localhost", "127.0.0.1"):
        pytest.exit(f"Abbruch: Tests würden gegen {engine.url.host} laufen, nicht gegen localhost!")

    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


#@pytest.fixture
#def test_init_db():

