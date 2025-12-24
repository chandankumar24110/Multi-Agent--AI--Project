from shared.llm import LLMClient

llm = LLMClient(use_mock=False)

MAX_ITERATIONS = 3


def deep_research_agent(state):
    iteration = state["iteration"]

    # Hard stop to prevent infinite loops
    if iteration >= MAX_ITERATIONS:
        return {
            "confidence": 0.85,
            "iteration": iteration
        }

    prompt = f"""
You are a deep research agent.

User Query:
{state['user_query']}

Research Notes:
{state['research_notes']}

Decide if research is sufficient.
Answer with ONLY one word: SUFFICIENT or INSUFFICIENT.
"""

    response = llm.invoke(prompt)

    if "INSUFFICIENT" in response.upper():
        return {
            "confidence": 0.4,
            "iteration": iteration + 1
        }
    else:
        return {
            "confidence": 0.9,
            "iteration": iteration + 1
        }
