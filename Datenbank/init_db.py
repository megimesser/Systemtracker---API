import Datenbank.models  # noqa: F401 – Import nötig, damit die Modelle registriert werden
from Datenbank.db import Base, check_connection, engine


def init_db():
    Base.metadata.drop_all(bind=engine)     # löscht ALLE Tabellen – Daten weg!
    Base.metadata.create_all(bind=engine)
    print("Drop/Create wird ausgeführt")
    print("Tabellen erstellt.")


if __name__ == "__main__":
    if not check_connection():
        raise SystemExit(1)
    init_db()
