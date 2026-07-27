from langchain_groq import ChatGroq
from app.graph.state import AgentState
from app.graph.schemas import SupervisorDecision

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
structured_llm = llm.with_structured_output(SupervisorDecision)

SUPERVISOR_PROMPT = """You are a supervisor coordinating a team of agents to complete a task.

Task: {task}

Progress so far:
{messages}

Available agents:
- researcher: gathers information, searches the web for facts

Only the researcher is available right now. Decide whether the researcher should
continue gathering information, or whether enough has been found to return END.
"""


def supervisor_node(state: AgentState) -> dict:
    messages_so_far = "\n".join(state["messages"]) if state["messages"] else "None yet."

    prompt = SUPERVISOR_PROMPT.format(
        task = state["task"],
        messages = messages_so_far,
    )

    decision: SupervisorDecosion = structured_llm.invoke(prompt)

    print(f"[Supervisor] -> {decision.next_agent} | {decision.reasoning}")

    return {
        "next_agent": decision.next_agent,
        "iteration_count": state["iteration_count"] + 1,
        "messages": [f"Supervisor: {decision.reasoning}"],
    }