from langgraph.graph import StateGraph, END
from app.graph.state import AgentState
from app.graph.supervisor import supervisor_node
from app.graph.researcher import researcher_node
from app.graph.coder import coder_node
from app.graph.critic import critic_node

MAX_ITERATIONS = 8

def route_after_supervisor(state: AgentState) -> str:
    if state["next_agent"] == "END" or state["iteration_count"] >= MAX_ITERATIONS:
        return END
    return state["next_agent"]

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("researcher", researcher_node)
    graph.add_node("coder", coder_node)
    graph.add_node("critic", critic_node)

    graph.set_entry_point("supervisor")
    graph.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {"researcher": "researcher", "coder": "coder", "critic" : "critic", END: END},
    )
    graph.add_edge("researcher", "supervisor")
    graph.add_edge("coder", "supervisor")
    graph.add_edge("critic", "supervisor")

    return graph.compile()