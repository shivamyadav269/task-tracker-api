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