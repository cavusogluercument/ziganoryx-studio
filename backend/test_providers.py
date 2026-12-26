from providers import provider_status

def test_provider_status(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert provider_status()[0]["configured"] is False

def test_configured(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test")
    assert provider_status()[0]["configured"] is True
