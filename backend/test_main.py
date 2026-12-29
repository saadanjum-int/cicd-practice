import pytest
from fastapi.testclient import TestClient

from main import app, todos

client = TestClient(app)  # a pretend browser that calls the API


# Runs before every test, so each one starts with an empty list and cannot affect the others.
@pytest.fixture(autouse=True)
def empty_list():
    todos.clear()


# EXAMPLE. The name says what should be true, so a failure explains itself.
def test_added_todo_shows_in_list():
    # Arrange: prepare what the test needs
    new_todo = {"title": "learn CI"}

    # Act: do the one thing being tested
    response = client.post("/api/todos", json=new_todo)

    # Assert: check the result, and that it was really saved
    assert response.status_code == 201
    titles = [todo["title"] for todo in client.get("/api/todos").json()]
    assert titles == ["learn CI"]


# YOUR TURN. Write these one at a time and run them after each one.
#
# Normal use
#   1. test_new_todo_is_not_done
#   2. test_mark_done_changes_todo_to_done      POST   /api/todos/{id}/done
#   3. test_deleted_todo_is_gone_from_list      DELETE /api/todos/{id}  (returns 204)
#
# Wrong input
#   4. test_empty_title_is_rejected             expect 422, and nothing saved
#   5. test_title_with_only_spaces_is_rejected  expect 422, and nothing saved
#
# Things that do not exist
#   6. test_mark_done_on_missing_todo           expect 404
#   7. test_delete_missing_todo                 expect 404
#
# Side effects
#   8. test_deleting_one_todo_keeps_the_others
