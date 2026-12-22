from Datenbank.crud import speichere_positionen_docker, opener
from Datenbank.helper import lade_hostname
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
    print(abruf_dt)


    hostname = funktion[0]["hostname"]
    hostname = hostname.strip()

    image = funktion[0]["image"]
    image = image.strip()
    print(image)



    assert hostname == "test_2"
    assert image == "postgres:17"