from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langgraph.prebuilt import create_react_agent
from app.graph.state import AgentState

search_tool = DuckDuckGoSearchRun()

researcher_llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

researcher_agent = create_react_agent(
    model=researcher_llm,
    tools=[search_tool],
)

import time
from groq import BadRequestError

def researcher_node(state: AgentState) -> dict:
    latest_guidance = state["messages"][-1] if state["messages"] else state["task"]
    print(f"[Researcher] searching based on: {latest_guidance}")

    prompt = (
        f"Original task: {state['task']}\n"
        f"Supervisor's latest guidance: {latest_guidance}\n\n"
        f"Search for and summarize findings that address the supervisor's guidance in 3-4 sentences."
    )

    max_retries = 2
    for attempt in range(max_retries + 1):
        try:
            result = researcher_agent.invoke({"messages": [("user", prompt)]})
            final_message = result["messages"][-1].content
            print(f"[Researcher] findings: {final_message[:200]}...")
            return {"messages": [f"Researcher findings: {final_message}"]}
        except BadRequestError as e:
            print(f"[Researcher] tool call generation failed (attempt {attempt + 1}), retrying...")
            if attempt == max_retries:
                return {"messages": ["Researcher: search failed after retries, proceeding with limited information."]}
            time.sleep(1)