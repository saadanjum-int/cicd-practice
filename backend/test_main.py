from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_added_todo_shows_in_list():
    created = client.post("/api/todos", json={"title": "learn CI"})
    assert created.status_code == 201
    assert created.json() in client.get("/api/todos").json()


# YOUR TURN (exercise 2): an empty title should be rejected with status 422. Write that test.
