from contextlib import contextmanager

from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from config import DATABASE_DB, DATABASE_HOST, DATABASE_PORT, DATABASE_PW, DATABASE_USER


#Verbindung der Datenbank zum SQL - Container
DATABASE_URL = (
    # neue URL
    f"postgresql+psycopg2://{DATABASE_USER}:{DATABASE_PW}"
    f"@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_DB}"
)

# Erstellung einer Engine 
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=False
    )

# Session erzeugen 
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


def check_connection() -> bool:
    """Testet die Verbindung zur Datenbank, ohne beim Import abzustürzen."""

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print("Verbindung erfolgreich!")
        return True

    except OperationalError as e:
        print(f"Datenbankverbindung fehlgeschlagen: {e}")
        return False


class Base(DeclarativeBase):
    """Basisklasse für alle ORM-Modelle."""
    pass


def get_db():
    """Session mit garantiertem Aufräumen (Generator für FastAPI Depends)."""

    session = SessionLocal()

    try:
        yield session
        session.commit()

    except OperationalError as e:
        session.rollback()
        print(f"Datenbankverbindung fehlgeschlagen: {e}")
        raise

    except Exception as e:
        session.rollback()
        print(f"Unerwarteter Fehler: {e}")
        raise

    finally:
        session.close()


# Context-Manager-Variante für `with db_session() as session:` (z. B. in crud.py)
db_session = contextmanager(get_db)
