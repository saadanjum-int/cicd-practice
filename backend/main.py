from itertools import count
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()
todos = {}  # ponytail: lives in memory, resets on restart. Add a database if data must survive.
next_id = count(1)


class NewTodo(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/todos")
def list_todos():
    return list(todos.values())


@app.post("/api/todos", status_code=201)
def add_todo(todo: NewTodo):
    item = {"id": next(next_id), "title": todo.title, "done": False}
    todos[item["id"]] = item
    return item


@app.post("/api/todos/{todo_id}/done")
def mark_done(todo_id: int):
    if todo_id not in todos:
        raise HTTPException(404, "Todo not found")
    todos[todo_id]["done"] = True
    return todos[todo_id]


@app.delete("/api/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    if todos.pop(todo_id, None) is None:
        raise HTTPException(404, "Todo not found")


# In the Docker image the built React app sits in ./static. Locally, Vite serves it instead.
static = Path(__file__).parent / "static"
if static.is_dir():
    app.mount("/", StaticFiles(directory=static, html=True))
