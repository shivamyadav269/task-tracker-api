from typing import List, Literal, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(title="Task Tracker API")

TaskStatus = Literal["pending", "in_progress", "completed"]


class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: TaskStatus


class StatusUpdate(BaseModel):
    status: TaskStatus


tasks: List[Task] = []


def find_task(task_id: int) -> Optional[Task]:
    for task in tasks:
        if task.task_id == task_id:
            return task
    return None


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):
    if find_task(task.task_id) is not None:
        raise HTTPException(
            status_code=409,
            detail=f"Task with task_id {task.task_id} already exists",
        )
    tasks.append(task)
    return task


@app.get("/tasks", response_model=List[Task])
def list_tasks(
    status: Optional[TaskStatus] = Query(
        default=None,
        description="Optional filter: pending, in_progress, or completed",
    ),
):
    """Return all tasks, or only the tasks whose status matches the filter."""
    if status is None:
        return tasks
    return [task for task in tasks if task.status == status]


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Task with task_id {task_id} not found")
    return task


@app.patch("/tasks/{task_id}/status", response_model=Task)
def update_task_status(task_id: int, update: StatusUpdate):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Task with task_id {task_id} not found")
    task.status = update.status
    return task