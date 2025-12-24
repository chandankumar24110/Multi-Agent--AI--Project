
from langgraph.graph import StateGraph, END
from system_b.graph.state import ExecutionState
from system_b.agents.data_agent import data_agent
from system_b.agents.code_agent import code_agent
from system_b.agents.evaluation_agent import evaluation_agent
from system_b.agents.report_agent import report_agent


def build_graph():
    graph = StateGraph(ExecutionState)

    graph.add_node("data", data_agent)
    graph.add_node("code", code_agent)
    graph.add_node("evaluate", evaluation_agent)
    graph.add_node("report", report_agent)

    graph.set_entry_point("data")

    graph.add_edge("data", "code")
    graph.add_edge("code", "evaluate")
    graph.add_edge("evaluate", "report")
    graph.add_edge("report", END)

    return graph.compile()
