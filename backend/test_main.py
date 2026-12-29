import pytest
from fastapi.testclient import TestClient

from main import app, todos

client = TestClient(app)  # a pretend browser that calls the API


# Runs before every test, so each one starts with an empty list and cannot affect the others.
@pytest.fixture(autouse=True)
def empty_list():
    todos.clear()


# Small helpers, so each test shows only what matters.
def add(title):
    return client.post("/api/todos", json={"title": title})


def saved_titles():
    return [todo["title"] for todo in client.get("/api/todos").json()]


# --- Normal use ---


def test_added_todo_shows_in_list():
    response = add("learn CI")

    assert response.status_code == 201
    assert saved_titles() == ["learn CI"]


def test_mark_done_changes_todo_to_done():
    todo = add("learn CI").json()
    assert todo["done"] is False

    client.post(f"/api/todos/{todo['id']}/done")

    assert client.get("/api/todos").json()[0]["done"] is True


def test_deleting_one_todo_keeps_the_others():
    first = add("first").json()
    add("second")

    response = client.delete(f"/api/todos/{first['id']}")

    assert response.status_code == 204
    assert saved_titles() == ["second"]


# --- Wrong input: the same test runs once for each title in the list ---


@pytest.mark.parametrize("bad_title", ["", "   "])
def test_blank_title_is_rejected(bad_title):
    response = add(bad_title)

    assert response.status_code == 422
    assert saved_titles() == []


# --- Things that do not exist ---


def test_mark_done_on_missing_todo_returns_404():
    assert client.post("/api/todos/999/done").status_code == 404


def test_delete_missing_todo_returns_404():
    assert client.delete("/api/todos/999").status_code == 404
