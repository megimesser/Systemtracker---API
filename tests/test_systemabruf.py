from Systemtracker.systemabfrage import systemabruf, systemabruf_pipe


from config import (
    CPU_DATA,
    DISK_DATA,
    DOCKER_DATA,
    HOST_DATA,
    JOURNAL_DATA,
    MEM_DATA,
    RAM_DATA,
    TEMP_DATA,
    UPTIME_DATA,
)


from Systemtracker.helper import (
    df,
    docker_ps,
    free,
    host,
    journal,
    process_cpu,
    process_mem,
    temp,
    uptime,
)


from befehle import BEFEHLSKETTE, BEFEHLSKETTE_PIPE


def test_beispiel():
    eingabe = [1, 2, 3]          # Arrange: Daten vorbereiten
    ergebnis = sum(eingabe)      # Act: genau EINE Sache ausführen
    assert ergebnis == 6         # Assert: Ergebnis prüfen


test = ["df -h"]

def test_systemabruf(capfd):
    systemabruf(test)
    ergebnis = capfd.readouterr()

    assert "Filesystem" in ergebnis.out
    
"""
    with capfd.disabled():
        print("OUT:", repr(ergebnis.out))

        print("ERR:", repr(ergebnis.err))

"""


test_pipe = ["ps aux | head -10"]

def test_systemabruf_pipe(capfd):
    systemabruf_pipe(test_pipe)
    ergebnis = capfd.readouterr()

    assert "USER" in ergebnis.out

