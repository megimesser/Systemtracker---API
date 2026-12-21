import pytest
from Datenbank.db import DATABASE_URL, engine, verbindungs_test, SessionLocal, get_db, Base
from Fast.api import get_connection
from psycopg2 import sql
from psycopg2.extras import RealDictCursor

"""g
export DB_BIND_IP=127.0.0.1
docker compose up -d --wait
python -m pytest tests/integration -v
"""



@pytest.fixture
def test_db(autouse=True):
    if engine.url.host not in ("localhost", "127.0.0.1"):
        pytest.exit(f"Abbruch: Tests würden gegen {engine.url.host} laufen, nicht gegen localhost!")

    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


#@pytest.fixture
#def test_init_db():

#
@pytest.fixture
def verbindung():
    conn = get_connection()
    yield conn
    conn.close()


@pytest.fixture
def abruf_dt(verbindung):
    def _abruf_dt():
        with verbindung.cursor() as cursor:
            cursor.execute("SELECT * FROM dockerinformation")
            return cursor.fetchall()
    return _abruf_dt
            