from Datenbank.db import DATABASE_URL, engine, verbindungs_test, SessionLocal, get_db
import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from Datenbank.db import Base


def test_db_sessionmaker(test_db):
    print(DATABASE_URL)
    print("tests")
    t = verbindungs_test()

    assert t  == True









#Test 2: Fehlerfall. Daten dürfen danach nicht da sein, und der Fehler muss rausgehen.
