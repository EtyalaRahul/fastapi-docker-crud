from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tasks = []
next_id = 1

# some changes detected let's see will docker containers rebuild when triggered

class Task(BaseModel):
    title: str

@app.get("/")
def home():
    return {"message": "Backend is running"}

# READ
@app.get("/tasks")
def get_tasks():
    return tasks

# CREATE
@app.post("/tasks")
def add_task(task: Task):
    global next_id

    new_task = {
        "id": next_id,
        "title": task.title
    }

    tasks.append(new_task)
    next_id += 1

    return new_task

# UPDATE
@app.put("/tasks/{id}")
def update_task(id: int, task: Task):
    for item in tasks:
        if item["id"] == id:
            item["title"] = task.title
            return item

    raise HTTPException(404, "Task not found")

# DELETE
@app.delete("/tasks/{id}")
def delete_task(id: int):
    for item in tasks:
        if item["id"] == id:
            tasks.remove(item)
            return {"message": "Task deleted"}

    raise HTTPException(404, "Task not found")
