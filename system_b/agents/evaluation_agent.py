
def evaluation_agent(state):
    result = state["result"]

    if result is not None:
        evaluation = "Execution successful"
    else:
        evaluation = "Execution failed"

    return {"evaluation": evaluation}
