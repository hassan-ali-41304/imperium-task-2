from pydantic import BaseModel


class ChatRequest(BaseModel):
    user: str
    message: str


class ChatResponse(BaseModel):
    response: str
    latency: float