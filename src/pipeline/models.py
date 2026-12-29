from pydantic import BaseModel, Field


class Question(BaseModel):
    Question: str = Field(..., min_length = 1)


class Answer(BaseModel):
    content: str
    cost_usd: float = 0.0001
    retries: int = 0
