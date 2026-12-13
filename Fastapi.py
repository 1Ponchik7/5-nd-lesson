import enum
from itertools import count
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()
task_dict = {}

id_gen = count(start=1)

class Status(str, enum.Enum):
    todo = 'todo'
    in_progress = 'in_progress'
    done = 'done'

class Priority(str, enum.Enum):
    low = 'low'
    medium = 'medium'
    high = 'high'

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=0, max_length=500)
    status: Status = Status.todo
    priority: Priority = Priority.low
    is_completed: bool


class TaskUpdate(TaskCreate):
    pass

class TaskResponse(TaskCreate):
    id: int

@app.post("/tasks")
def create_task(task: TaskCreate):
    new_id = next(id_gen)
    new_task = {'id': new_id,
                'title': task.title,
                'description': task.description,
                'status': task.status,
                'priority': task.priority,
                'is_completed': task.is_completed}
    task_dict[new_id] = new_task
    return new_task

@app.get("/tasks")
def get_tasks():
    return task_dict

@app.get("/tasks/{task_id}")
def get_task_from_id(task_id: int):
    if task_id not in task_dict:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task_dict[task_id]

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    if task_id not in task_dict:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    task_dict[task_id] = {'id': task_id,
                          'title': task.title,
                          'description': task.description,
                          'status': task.status,
                          'priority': task.priority,
                          'is_completed': task.is_completed}
    return task_dict

@app.delete("/tasks/{task_id}")
def delete(task_id: int):
    if task_id not in task_dict:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    del task_dict[task_id]
    return task_dict