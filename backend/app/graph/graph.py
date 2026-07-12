from langgraph.graph import StateGraph, END
from app.graph.state import AgentState
from app.graph.supervisor import supervisor_node

def researcher_stub(state: AgentState) -> dict:
    print("[Researcher] pretending to research...")
    return {"messages": ["Researcher did stub work"]}

def route_after_supervisor(state: AgentState) -> str:
    return END if state["next_agent"] == "END" else "researcher"

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("researcher", researcher_stub)

    graph.set_entry_point("supervisor")
    graph.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {"researcher": "researcher", END: END},
    )
    graph.add_edge("researcher", "supervisor")  # loop back — key pattern

    return graph.compile()