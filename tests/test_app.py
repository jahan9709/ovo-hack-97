from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"ok": True}


def test_index():
    r = client.get("/")
    assert r.status_code == 200
    assert "OVO Hack 48" in r.text
