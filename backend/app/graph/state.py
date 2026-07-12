from typing import TypedDict, Annotated
import operator

class AgentState(TypedDict):
    task: str
    messages: Annotated[list[str], operator.add]
    next_agent: str
    iteration_count: int