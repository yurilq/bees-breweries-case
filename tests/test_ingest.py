from src.ingest import fetch_all_breweries

class DummyResp:
    def __init__(self, status_code, payload):
        self.status_code = status_code
        self._payload = payload
    def json(self):
        return self._payload
    def raise_for_status(self):
        raise RuntimeError("bad status")

def test_fetch_paginates(monkeypatch):
    calls = {"n": 0}

    def fake_get(url, params=None, timeout=None):
        calls["n"] += 1
        page = params["page"]
        if page == 1:
            return DummyResp(200, [{"id": "1"}])
        if page == 2:
            return DummyResp(200, [{"id": "2"}])
        return DummyResp(200, [])  # stop

    import requests
    monkeypatch.setattr(requests.Session, "get", lambda self, url, params=None, timeout=None: fake_get(url, params, timeout))

    rows = fetch_all_breweries("http://fake", per_page=200)
    assert [r["id"] for r in rows] == ["1", "2"]
    assert calls["n"] == 3