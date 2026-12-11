import pytest

from app import app


@pytest.fixture()
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_index(client):
    resp = client.get("/")
    assert resp.status_code == 200
    body = resp.get_json()
    assert body["service"] == "flask-cicd-demo"
    assert body["status"] == "ok"


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "healthy"


def test_add(client):
    resp = client.get("/add?a=2&b=3")
    assert resp.status_code == 200
    assert resp.get_json()["result"] == 5


def test_add_rejects_non_number(client):
    assert client.get("/add?a=x&b=3").status_code == 400


def test_divide(client):
    resp = client.get("/divide?a=10&b=4")
    assert resp.status_code == 200
    assert resp.get_json()["result"] == 2.5


def test_divide_by_zero_returns_400(client):
    resp = client.get("/divide?a=1&b=0")
    assert resp.status_code == 400, "除数为 0 时应返回 400，而不是 500"
    assert "error" in resp.get_json()
