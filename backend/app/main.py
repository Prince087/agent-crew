from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from app.graph.graph import build_graph


app = FastAPI(title = "Agent Crew API")
compiled_graph = build_graph()

class TaskRequest(BaseModel):
    task: str

@app.post("/run-task")
def run_task(request: TaskRequest):
    result = compiled_graph.invoke({
        "task": request.task,
        "messages": [],
        "next_agent": "supervisor",
        "iteration_count": 0,
    })
    return result

@app.get("/health")
def health():
    return {"status": "ok"}