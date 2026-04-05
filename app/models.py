from pydantic import BaseModel
from typing import Optional

class Message(BaseModel):
    role: str        # "user" or "assistant"
    content: str

class ChatRequest(BaseModel):
    session_id: str
    message: str
    history: list[Message] = []

class ChatResponse(BaseModel):
    reply: str
    lead_captured: Optional[dict] = None
    session_id: str

class Lead(BaseModel):
    name: str
    phone: str
    city: str
    bill: str
    house_type: str
    language: str
    interested: bool
    session_id: str
    timestamp: str