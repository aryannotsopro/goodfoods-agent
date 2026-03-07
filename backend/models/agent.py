from pydantic import BaseModel
from typing import List, Optional, Any, Dict

class Message(BaseModel):
    role: str # "user", "assistant", "system", "tool"
    content: Optional[str] = None
    name: Optional[str] = None
    tool_calls: Optional[List[Dict[str, Any]]] = None
    tool_call_id: Optional[str] = None

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ToolCallInfo(BaseModel):
    id: str
    name: str
    arguments: str

class ChatResponse(BaseModel):
    session_id: str
    message: str
    tool_calls: List[ToolCallInfo] = []
