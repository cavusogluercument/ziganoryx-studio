from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_invalid_upscale_factor():
    assert client.post("/canvas/upscale?factor=3", content=b"bad").status_code == 422

def test_invalid_ai_edit_payload():
    assert client.post("/canvas/ai-edit", json={"prompt": "edit", "image": "bad", "mask": "bad"}).status_code == 422

def test_blank_ai_edit_prompt():
    assert client.post("/canvas/ai-edit", json={"prompt": " ", "image": "", "mask": ""}).status_code == 422

def test_oversized_upscale_request():
    assert client.post("/canvas/upscale?factor=2", content=b"x" * (10 * 1024 * 1024 + 1)).status_code == 413
