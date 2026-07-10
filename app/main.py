"""Tiny task-tracker API.

Deliberately simple so the DevOps tooling around it (Docker, CI/CD,
eventually Terraform + Kubernetes) is the focus, not the app logic.
"""
from __future__ import annotations

from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task Tracker", version="0.1.0")

# In-memory store. Swap for the Postgres service in docker-compose.yml
# as a reinforcement exercise (see README "Exercises" section).
_tasks: dict[str, "Task"] = {}


class TaskIn(BaseModel):
    title: str
    done: bool = False


class Task(TaskIn):
    id: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    return list(_tasks.values())


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskIn) -> Task:
    task = Task(id=str(uuid4()), **payload.model_dump())
    _tasks[task.id] = task
    return task


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: str) -> Task:
    task = _tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: str) -> None:
    if task_id not in _tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del _tasks[task_id]
