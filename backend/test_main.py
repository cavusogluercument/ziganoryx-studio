from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    assert client.get('/health').json()['status'] == 'ok'

def test_modules():
    assert len(client.get('/modules').json()) == 6
