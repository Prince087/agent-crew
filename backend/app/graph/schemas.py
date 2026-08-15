from pydantic import BaseModel, Field
from typing import Literal

class SupervisorDecision(BaseModel):
    reasoning: str = Field(
        description="One sentence explaining which agent should act next and why"
    )
    next_agent: Literal["researcher", "coder", "critic", "END"] = Field(
        description="Which agent should act next, or END if the task is complete"
    )

class CriticReview(BaseModel):
    reasoning: str = Field(
        description="Explanation of what was checked and why it passes or fails"
    )
    verdict: Literal["approved", "needs_revision"] = Field(
        description="Whether the reviewed work is acceptable or needs to be redone"
    )
    feedback: str = Field(
        description="If needs_revision, specific actionable guidance on what to fix. Empty string if approved."
    )
    