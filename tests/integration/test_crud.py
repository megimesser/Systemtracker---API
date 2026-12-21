import pytest
from Datenbank.db import  DATABASE_URL, engine, verbindungs_test, SessionLocal, get_db, Base
from Datenbank.init_db import init_db
from Datenbank.crud import speichere_positionen_docker, opener
from Datenbank.helper import lade_hostname
from sqlalchemy import text
from sqlalchemy.engine import Connection
from pathlib import Path




DATEN = Path(__file__).parent.parent / "data"


def test_fixture_liefert_verbindung(verbindung):
    print(type(verbindung))
    #assert isinstance(verbindung, Connection)
    assert not verbindung.closed


def test_abruf_dt(test_db, abruf_dt):

    # Variablen
    docker = (DATEN / "docker.json")
    counter = (DATEN / "counter.json")
    hostname = (DATEN / "host.json")

   

    # In Datenbank schreiben
    speichere_positionen_docker(counter,opener(docker),lade_hostname(hostname))

    funktion = abruf_dt()


    hostname = funktion[0]["hostname"]
    hostname = hostname.strip()

    image = funktion[0]["image"]
    image = image.strip()



    assert hostname == "test_2"
    assert image == "test-CRUD"