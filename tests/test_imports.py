def test_datenbank_models_importierbar():
    import Datenbank.models  # noqa: F401


def test_helper_importierbar():
    import Systemtracker.helper  # noqa: F401


def test_models_sind_registriert():
    from Datenbank.db import Base
    import Datenbank.models  # noqa: F401

    tabellen = Base.metadata.tables
    print(tabellen)
    assert "cpuinformation" in tabellen          # Name einer deiner Tabellen, z. B. aus models.py