
from fastapi import FastAPI
from pydantic import BaseModel
from system_b.graph.graph import build_graph

app = FastAPI(title="System B - Execution Engine")

graph = build_graph()


class ExecutionRequest(BaseModel):
    task: str


@app.post("/execute")
def execute_task(req: ExecutionRequest):
    result = graph.invoke({
        "task": req.task,
        "data": None,
        "result": None,
        "evaluation": "",
        "report": ""
    })

    return {
        "report": result["report"],
        "evaluation": result["evaluation"],
        "result": result["result"]
    }
