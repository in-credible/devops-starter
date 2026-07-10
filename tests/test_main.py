from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_list_task():
    resp = client.post("/tasks", json={"title": "Learn Terraform"})
    assert resp.status_code == 201
    task = resp.json()
    assert task["title"] == "Learn Terraform"
    assert task["done"] is False

    resp = client.get("/tasks")
    assert resp.status_code == 200
    assert any(t["id"] == task["id"] for t in resp.json())


def test_get_missing_task_404():
    resp = client.get("/tasks/does-not-exist")
    assert resp.status_code == 404


def test_delete_task():
    resp = client.post("/tasks", json={"title": "temp"})
    task_id = resp.json()["id"]

    resp = client.delete(f"/tasks/{task_id}")
    assert resp.status_code == 204

    resp = client.get(f"/tasks/{task_id}")
    assert resp.status_code == 404
