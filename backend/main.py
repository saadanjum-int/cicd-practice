from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI()
todos = []  # ponytail: lives in memory, resets on restart. Add a database if data must survive.


class NewTodo(BaseModel):
    title: str = Field(min_length=1)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/todos")
def list_todos():
    return todos


@app.post("/api/todos", status_code=201)
def add_todo(todo: NewTodo):
    item = {"id": len(todos) + 1, "title": todo.title}
    todos.append(item)
    return item


# In the Docker image the built React app sits in ./static. Locally, Vite serves it instead.
static = Path(__file__).parent / "static"
if static.is_dir():
    app.mount("/", StaticFiles(directory=static, html=True))
