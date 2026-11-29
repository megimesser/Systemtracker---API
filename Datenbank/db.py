from sqlalchemy import create_engine
from contextlib import contextmanager
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from config import DATABASE_PW,DATABASE_DB,DATABASE_USER

#Verbindung der Datenbank zum SQL - Container
DATABASE_URL = (
    # neue URL
    f"postgresql+psycopg2://{DATABASE_USER}:{DATABASE_PW}@192.168.178.30:5433/{DATABASE_DB}"
    #f"postgresql+psycopg://{DATABASE_USER}:{DATABASE_PW}@localhost:5433/{DATABASE_DB}"
)

"""
Datenbank - URL für Zugriff auf anderen Server
DATABASE_URL = (
    f"postgresql+psycopg://{DATABASE_USER}:{DATABASE_PW}@localhost:5433/{DATABASE_DB}"
)

"""

#Verbindung deaful

# Erstellung einer Engine 
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=False
    )

# Verbindung testen 
with engine.connect() as connection:
    print("Verbindung erfolgreich!")

# Session erzeugen 
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

Base = DeclarativeBase()


class Base(DeclarativeBase):
    """Basisklasse für alle ORM-Modelle."""
    pass


from contextlib import contextmanager
from sqlalchemy.exc import OperationalError




@contextmanager
def get_session():
    """Session mit garantiertem Aufräumen."""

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




def get_db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()