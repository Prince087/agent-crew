from langchain_groq import ChatGroq
from app.graph.state import AgentState
from app.graph.schemas import SupervisorDecision

reasoning_llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
decision_llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0).with_structured_output(SupervisorDecision)

SUPERVISOR_PROMPT = """You are a supervisor coordinating a team of agents to complete a task.

Task: {task}

Progress so far:
{messages}

Available agents:
- researcher: gathers information, searches the web for facts
- coder: writes and executes Python code to compute, transform, or demonstrate something
- critic: reviews the latest research or code output for correctness, completeness, and quality

IMPORTANT: If "Progress so far" says "None yet.", NO work has been done. You must
NOT return END on the first turn — route to researcher or coder first.

IMPORTANT: Code written by the coder that includes its own self-checks (e.g. a
verify() function, an assert, a comparison to sorted()) is NOT the same as
independent review. If the task asks for a second agent, independent check,
or verification by someone other than the one who did the work, you MUST
route to critic after the coder finishes — self-verification inside the
generated code does not satisfy this requirement.

Think step by step about what has been done and what agent should act next, or
whether the task is complete (END). Only use coder if the task needs code run.
Do not send the same piece of work to critic more than once.
"""

from groq import BadRequestError
import time

def supervisor_node(state: AgentState) -> dict:
    messages_so_far = "\n".join(state["messages"]) if state["messages"] else "None yet."
    prompt = SUPERVISOR_PROMPT.format(task=state["task"], messages=messages_so_far)

    reasoning_response = reasoning_llm.invoke(prompt)
    reasoning_text = reasoning_response.content

    extraction_prompt = f"""Based on this reasoning, extract the routing decision:

{reasoning_text}

Respond with the agent that should act next (researcher, coder, critic, or END) and a one-sentence summary of the reasoning above."""

    decision = None
    for attempt in range(3):
        try:
            decision = decision_llm.invoke(extraction_prompt)
            break
        except BadRequestError as e:
            print(f"[Supervisor] extraction failed (attempt {attempt + 1}): {e}")
            time.sleep(1)

    if decision is None:
        return {"next_agent": "END", "iteration_count": state["iteration_count"] + 1,
                "messages": ["Supervisor: extraction failed repeatedly, ending task."]}

    # Hard safety check: can't be done if nothing has happened yet
    if not state["messages"] and decision.next_agent == "END":
        print("[Supervisor] blocked hallucinated END on first turn, forcing researcher/coder decision")
        decision.next_agent = "coder" if any(w in state["task"].lower() for w in ["code", "calculate", "compute", "script"]) else "researcher"
        decision.reasoning = "No work has been done yet; routing to begin the task."

    print(f"[Supervisor] -> {decision.next_agent} | {decision.reasoning}")

    return {
        "next_agent": decision.next_agent,
        "iteration_count": state["iteration_count"] + 1,
        "messages": [f"Supervisor: {decision.reasoning}"],
    }