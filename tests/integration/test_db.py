from Datenbank.db import DATABASE_URL, verbindungs_test


def test_db_sessionmaker(test_db):
    print(DATABASE_URL)
    print("tests")
    t = verbindungs_test()

    assert t  == True









#Test 2: Fehlerfall. Daten dürfen danach nicht da sein, und der Fehler muss rausgehen.
