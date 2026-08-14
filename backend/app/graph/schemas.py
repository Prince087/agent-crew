from pydantic import BaseModel, Field
from typing import Literal

class SupervisorDecision(BaseModel):
    reasoning: str = Field(
        description="One sentence explaining which agent should act next and why"
    )
    next_agent: Literal["researcher", "coder", "END"] = Field(
        description="Which agent should act next, or END if the task is complete"
    )
    