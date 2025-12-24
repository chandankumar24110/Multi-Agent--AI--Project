from typing import TypedDict, List


class AgentState(TypedDict):
    user_query: str
    plan: List[str]
    research_notes: List[str]
    final_answer: str
    confidence: float
    iteration: int
