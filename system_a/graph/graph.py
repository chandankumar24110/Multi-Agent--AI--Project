from langgraph.graph import StateGraph, END
from system_a.graph.state import AgentState
from system_a.agents.planner_agent import planner_agent
from system_a.agents.research_agent import research_agent
from system_a.agents.reasoning_agent import reasoning_agent
from system_a.agents.deep_research_agent import deep_research_agent


def should_continue(state: AgentState):
    if state["confidence"] < 0.8:
        return "research"
    return "reasoning"


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_agent)
    graph.add_node("research", research_agent)
    graph.add_node("deep_research", deep_research_agent)
    graph.add_node("reasoning", reasoning_agent)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "research")
    graph.add_edge("research", "deep_research")

    graph.add_conditional_edges(
        "deep_research",
        should_continue,
        {
            "research": "research",
            "reasoning": "reasoning",
        },
    )

    graph.add_edge("reasoning", END)

    return graph.compile()
