from app import app

client = app.test_client()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_list_items():
    assert len(client.get("/items").get_json()) == 3


def test_missing_item_returns_404():
    assert client.get("/items/99").status_code == 404
