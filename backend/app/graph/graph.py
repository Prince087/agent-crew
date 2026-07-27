from langgraph.graph import StateGraph, END
from app.graph.state import AgentState
from app.graph.supervisor import supervisor_node
from app.graph.researcher import researcher_node

MAX_ITERATIONS = 6

def route_after_supervisor(state: AgentState) -> str:
    if state["next_agent"] == "END" or state["iteration_count"] >= MAX_ITERATIONS:
        return END
    return "researcher"

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("researcher", researcher_node)

    graph.set_entry_point("supervisor")
    graph.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {"researcher": "researcher", END: END},
    )
    graph.add_edge("researcher", "supervisor")

    return graph.compile()