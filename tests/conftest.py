import pytest
from pathlib import Path
import json 


DATEN = Path(__file__).parent / "data"
#Vorbereitung welche Python für die Tests bereitstellt

"""
import pytest

@pytest.fixture
def beispielzeilen():
    return ["45.2 a", "47.0 b"]

def test_irgendwas(beispielzeilen):     # Name als Parameter → pytest liefert den Rückgabewert
    assert len(beispielzeilen) == 2
"""

#### Fixtures können andere Fixtures nutzen und Funktionen zurückgeben 
### nennt sich Fabrik - Fixtures

# Yield 
# Alles in yield wird vor dem Testausgeführt 

"""
@pytest.fixture
def verbindung():
    v = oeffne_verbindung()      # Setup
    yield v                      # → Test läuft
    v.close()                    # Teardown
"""

@pytest.fixture
def test_url():
    return "http://localhost:8000"

@pytest.fixture
def test_timeout():
    return 10


@pytest.fixture
def data_delivery(tmp_path):
    def _data_delivery(path,function,lines):
        ziel = tmp_path / path

        function(lines, ziel)

        daten = json.loads(ziel.read_text())

        return daten
    return _data_delivery



# Parameter von Fixtures sind immer andere Fixtures
@pytest.fixture
def read_in():
    def _read_in(data_file):

        lines = (DATEN / data_file ).read_text().splitlines()  

        return lines

    return _read_in


    
