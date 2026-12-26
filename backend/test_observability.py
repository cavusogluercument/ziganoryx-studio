from fastapi import FastAPI
from fastapi.testclient import TestClient
from observability import RequestDiagnostics

def test_request_id_and_safe_error():
    app = FastAPI()
    app.add_middleware(RequestDiagnostics)
    @app.get("/ok")
    def ok():
        return {"ok": True}
    @app.get("/error")
    def error():
        raise RuntimeError("private detail")
    client = TestClient(app)
    first = client.get("/ok")
    second = client.get("/error")
    assert len(first.headers["x-request-id"]) == 32
    assert second.status_code == 500
    assert second.json()["request_id"] == second.headers["x-request-id"]
    assert first.headers["x-request-id"] != second.headers["x-request-id"]
    assert "private detail" not in second.text
