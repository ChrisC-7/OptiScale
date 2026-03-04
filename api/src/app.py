from fastapi import FastAPI
from enum import Enum
from pydantic import BaseModel


class TaskStatus(Enum):
    PENDING = 1
    RUNNING = 2
    SUCCEED = 3
    FAILED = 4

class TaskRequest(BaseModel):
    A: list[list[float]]
    b: list[float]

class TaskRecord(BaseModel):
    task_id: int
    status: TaskStatus
    problem_status: str
    problem: TaskRequest
    result: str
    error: str


app = FastAPI()

next_id = 1



@app.get("/health")
def get_status():
    return {"status": "ok"}

@app.post("/task")
def add_task(req: TaskRequest):
    row_A = len(req.A)
    col_A = len(len(req.A[0])) 
    dim_b = len(req.b)
    if any(len(row) != col_A for row in req.A):
        return {"error": "A must be a rectangular matrix"}, 200
    if dim_b != row_A:
        return {"error": "b length must match number of rows in A"}, 200
    return {"task_id": next_id,
            "status": "PENDING",
            "problem": req}

@app.get("/tasks/<int:task_id>")
def get_tasks(task_id:int):
    return {
        "task_id" : task_id,
        "status": "PENDING|RUNNING|SUCCEEDED|FAILED", 
        "result": ...
    } 