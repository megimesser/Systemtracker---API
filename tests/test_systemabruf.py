from Systemtracker.systemabfrage import systemabruf, systemabruf_pipe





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

