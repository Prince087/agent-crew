from app.graph.state import AgentState

def supervisor_node(state: AgentState) -> dict:
    print(f"[Supervisor] iteration {state['iteration_count']}, task: {state['task']}")

    if state["iteration_count"] >= 2:
        return {"next_agent": "END", "iteration_count": state["iteration_count"] + 1}

    return {
        "next_agent": "researcher",
        "iteration_count": state["iteration_count"] + 1,
        "messages": [f"Supervisor routing to researcher (iteration {state['iteration_count']})"],
    }