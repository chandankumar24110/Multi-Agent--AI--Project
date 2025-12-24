
def report_agent(state):
    report = f"""
TASK:
{state['task']}

RESULT:
{state['result']}

EVALUATION:
{state['evaluation']}
"""

    return {"report": report.strip()}
