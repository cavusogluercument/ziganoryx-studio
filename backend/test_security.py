from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_foreign_origin_rejected():
    assert client.post("/projects", headers={"Origin":"https://example.com"}, json={"name":"test"}).status_code == 403

def test_foreign_host_rejected():
    assert client.get("/health", headers={"Host":"example.com"}).status_code == 400

def test_fake_png_rejected():
    assert client.post("/media", headers={"Content-Type":"image/png"}, content=b"not png").status_code == 415

def test_security_headers():
    response = client.get("/health")
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["cache-control"] == "no-store"
