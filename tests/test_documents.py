from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_rejects_unsupported_type():
    r = client.post("/documents", files={"file": ("a.txt", b"hello", "text/plain")})
    assert r.status_code == 415