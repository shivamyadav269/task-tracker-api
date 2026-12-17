import pytest
from fastapi.testclient import TestClient

from app import app, tasks

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_tasks():
    # Start every test with an empty task list.
    tasks.clear()
    yield
    tasks.clear()


def make_task(task_id=1, status="pending"):
    return {"task_id": task_id, "title": "Test", "description": "Test task", "status": status}


def test_create_and_get_task():
    assert client.post("/tasks", json=make_task()).status_code == 201
    response = client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json()["title"] == "Test"


def test_get_missing_task_returns_404():
    assert client.get("/tasks/99").status_code == 404


def test_duplicate_task_returns_409():
    client.post("/tasks", json=make_task())
    assert client.post("/tasks", json=make_task()).status_code == 409


def test_invalid_status_returns_422():
    assert client.post("/tasks", json=make_task(status="done")).status_code == 422


def test_list_with_status_filter():
    client.post("/tasks", json=make_task(1, "pending"))
    client.post("/tasks", json=make_task(2, "completed"))
    filtered = client.get("/tasks", params={"status": "completed"}).json()
    assert [task["task_id"] for task in filtered] == [2]
    assert len(client.get("/tasks").json()) == 2


def test_patch_status():
    client.post("/tasks", json=make_task())
    response = client.patch("/tasks/1/status", json={"status": "in_progress"})
    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_patch_missing_task_returns_404():
    response = client.patch("/tasks/99/status", json={"status": "completed"})
    assert response.status_code == 404