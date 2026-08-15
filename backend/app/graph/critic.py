from langchain_groq import ChatGroq
from app.graph.state import AgentState
from app.graph.schemas import CriticReview

critic_llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0).with_structured_output(CriticReview)

CRITIC_PROMPT = """You are a critic reviewing work done so far on this task.

Task: {task}

Work completed so far:
{messages}

Review the MOST RECENT piece of work (researcher findings or coder output) for:
- Correctness: does the code/answer actually do what was asked?
- Completeness: is anything obviously missing?
- Quality: are there errors, hallucinations, or unclear claims?

Give a verdict of "approved" or "needs_revision". If needs_revision, give specific,
actionable feedback the next agent can act on directly — not vague criticism.
"""

def critic_node(state: AgentState) -> dict:
    messages_so_far = "\n".join(state["messages"]) if state["messages"] else "Nothing yet."
    prompt = CRITIC_PROMPT.format(task=state["task"], messages=messages_so_far)

    review: CriticReview = critic_llm.invoke(prompt)

    print(f"[Critic] verdict: {review.verdict} | {review.reasoning}")

    if review.verdict == "approved":
        summary = f"Critic: APPROVED. {review.reasoning}"
    else:
        summary = f"Critic: NEEDS REVISION. {review.feedback}"

    return {
        "messages": [summary],
    }