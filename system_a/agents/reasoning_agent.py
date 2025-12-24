import re
from shared.llm import LLMClient
from a2a.client import delegate_to_system_b

# ✅ Use real OpenAI GPT
llm = LLMClient(use_mock=False)


def reasoning_agent(state):
    query = state["user_query"]

    # 🔹 1. Handle simple math directly via System B
    if re.match(r"^[0-9+\-*/ ().]+$", query):
        exec_result = delegate_to_system_b(
            task=f"Compute: {query}"
        )
        return {
            "final_answer": f"The answer is {exec_result['result']}."
        }

    # 🔹 2. Delegate execution/analysis to System B
    execution_result = delegate_to_system_b(
        task=f"Analyze research results for: {query}"
    )

    # 🔹 3. Ask GPT to generate ONLY the final answer
    prompt = f"""
You are an expert AI assistant.

Answer the user question clearly and concisely.
Do NOT mention agents, tools, or execution details.

User Question:
{query}

Key Research Findings:
{state['research_notes']}

Execution Summary:
{execution_result}

Return ONLY the final answer.
"""

    final_answer = llm.invoke(prompt)

    return {"final_answer": final_answer.strip()}
