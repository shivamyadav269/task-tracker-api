# Task Tracker API

A simple task tracker built with FastAPI. Tasks are stored in memory.

## Setup

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

## Run

    uvicorn app:app --reload

Open http://127.0.0.1:8000/docs to try the API.

## Endpoints

- POST /tasks: create a task
- GET /tasks: list tasks (optional `status` filter)
- GET /tasks/{task_id}: get one task
- PATCH /tasks/{task_id}/status: update a task's status