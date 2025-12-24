
def code_agent(state):
    data = state["data"]

    # Simulated execution logic
    numbers = data.get("numbers", [])
    result = sum(numbers)

    return {"result": result}
