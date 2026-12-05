import json
from Systemtracker.helper import df
from pathlib import Path

DATEN = Path(__file__).parent / "data"


# Test df - helperfunction
def test_df_parser(tmp_path):
    lines = (DATEN / "df_beispiel.txt").read_text().splitlines()  # Arrange: feste Eingabe

    teststring = lines[0].lower()
    strippart = teststring[0:10]
    print(strippart)
    
    ziel = tmp_path / "df.json"

    df(lines, ziel)                        

    daten = json.loads(ziel.read_text())

    strippart_2 = list(daten[0])[0]
    strippart_2 = str(strippart_2)


    assert strippart == strippart_2    # Assert: du kennst die Datei, also weißt du exakt, was rauskommen muss
