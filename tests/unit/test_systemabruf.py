from Systemtracker.systemabfrage import systemabruf, systemabruf_pipe
from types import SimpleNamespace
from config import DISK_DATA, CPU_DATA
import Systemtracker.systemabfrage as sa
import subprocess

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



# Monkeypatching als Arrange → Act → Assert

#Stub
def test_df_ausgabe_landet_beim_df_parser(monkeypatch):
    def fake_run(befehl, **kwargs):
        print(f"\n[1] fake_run aufgerufen mit befehl={befehl}")
        objekt = SimpleNamespace(stdout="Zeile A\nZeile B\n", returncode=0)
        print(f"[2] fake_run gibt zurück: {objekt}")
        return objekt

    # Spion
    aufrufe = []
    def fake_df(lines, pfad):
        print(f"[3] fake_df aufgerufen mit lines={lines}, pfad={pfad}")
        aufrufe.append((lines, pfad))

    monkeypatch.setattr("Systemtracker.systemabfrage.subprocess.run", fake_run)
    monkeypatch.setattr("Systemtracker.systemabfrage.df", fake_df)

    # Act
    systemabruf(["df -h"])

    # Assert
    print(f"[4] Inhalt von aufrufe nach dem Lauf: {aufrufe}")
    assert aufrufe == [(["Zeile A", "Zeile B"], DISK_DATA)]


    # Fixtures
    # Parametisierung
    # Fehler und Attrappen 
    # Datenbank Tests
    # Fast API test
    # Coverage test


def test_pipe_ausgabe_landet_beim_process_cpu(monkeypatch):
    class FakeStdout:
        def close(self):
            pass

    class FakePopen:
        def __init__(self, befehl, **kwargs):
            self.stdout = FakeStdout()
        def wait(self):
            return 0

    def fake_run(befehl, **kwargs):
        return SimpleNamespace(stdout="Zeile A\nZeile B\n", returncode=0)

    aufrufe = []
    def fake_parser(lines, pfad):
        aufrufe.append((lines, pfad))

    monkeypatch.setattr("Systemtracker.systemabfrage.subprocess.Popen", FakePopen)
    monkeypatch.setattr("Systemtracker.systemabfrage.subprocess.run", fake_run)
    monkeypatch.setattr("Systemtracker.systemabfrage.process_cpu", fake_parser)

    systemabruf_pipe(["ps aux --sort=-%cpu | head -10"])

    assert aufrufe == [(["Zeile A", "Zeile B"], CPU_DATA)]



def test_alle_befehle_werden_ausgefuehrt(monkeypatch):
    # Arrange
    def fake_run(befehl, **kwargs):
        return SimpleNamespace(stdout="Zeile A\n", returncode=0)

    df_aufrufe = []
    host_aufrufe = []

    monkeypatch.setattr("Systemtracker.systemabfrage.subprocess.run", fake_run)
    monkeypatch.setattr(___, lambda lines, pfad: df_aufrufe.append(pfad))
    monkeypatch.setattr(___, lambda lines, pfad: host_aufrufe.append(pfad))

    # Act
    systemabruf(___)                 # zwei Befehle in der Liste

    # Assert
    assert len(df_aufrufe) == ___
    assert len(host_aufrufe) == ___