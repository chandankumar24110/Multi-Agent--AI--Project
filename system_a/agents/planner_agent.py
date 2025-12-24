from shared.llm import LLMClient

# Use real OpenAI GPT
llm = LLMClient(use_mock=False)


def planner_agent(state):
    query = state["user_query"]

    prompt = f"""
You are a planning agent in a multi-agent system.

User query:
{query}

Break this task into clear, minimal steps.
Return ONLY a numbered list.
Do not add explanations.
"""

    response = llm.invoke(prompt)

    # Convert LLM output into a clean list
    plan = [
        line.strip().lstrip("0123456789. ")
        for line in response.splitlines()
        if line.strip()
    ]

    return {"plan": plan}
