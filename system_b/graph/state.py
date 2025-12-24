
from typing import TypedDict, Any


class ExecutionState(TypedDict):
    task: str
    data: Any
    result: Any
    evaluation: str
    report: str
