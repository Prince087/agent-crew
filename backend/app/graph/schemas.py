from pydantic import BaseModel, Field
from typing import Literal

class SupervisorDecision(BaseModel):
    next_agent: Literal["researcher", "coder", "critic", "END"] = Field(
        description = "Which agent should act next, or END if  the task is complete"
    )
    reasoning: str = Field(
        description = "One sentence explaining why this agent was chosen"
    )
    