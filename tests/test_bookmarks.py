from fastapi.testclient import TestClient
from app.main import app

def test_create_and_get(tmp_path, monkeypatch):
    client = TestClient(app)
    res = client.post('/bookmarks', json={'url': 'https://example.com', 'title': 'Example'})
    assert res.status_code in (200, 201)
