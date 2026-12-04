import pytest

@pytest.fixture
def test_url():
    return "http://localhost:8000"

@pytest.fixture
def test_timeout():
    return 10