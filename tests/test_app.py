
import sqlite3
import pytest
import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"

    monkeypatch.setattr(app_module, "DATABASE", str(test_db))

    app_module.init_db()
    app_module.app.config["TESTING"] = True

    with app_module.app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_task(client):
    response = client.post("/add", data={
        "title": "Complete DevOps Project",
        "priority": "High"
    })

    assert response.status_code == 302

    response = client.get("/")
    assert b"Complete DevOps Project" in response.data


def test_complete_task(client):
    client.post("/add", data={
        "title": "Test Task",
        "priority": "Medium"
    })

    client.get("/complete/1")

    conn = app_module.get_db()
    task = conn.execute(
        "SELECT status FROM tasks WHERE id = 1"
    ).fetchone()
    conn.close()

    assert task["status"] == "Completed"


def test_delete_task(client):
    client.post("/add", data={
        "title": "Delete This Task",
        "priority": "Low"
    })

    client.get("/delete/1")

    response = client.get("/")
    assert b"Delete This Task" not in response.data
