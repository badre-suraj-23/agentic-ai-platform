from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=2,
        max_length=1000,
        description="User Question"
    )


class ChatResponse(BaseModel):
    answer: str
    