from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from ..models.agent import ChatRequest, ChatResponse
from ..services.agent_service import AgentService

router = APIRouter(prefix="/api/agent", tags=["agent"])
agent_service = AgentService()

@router.post("/chat", response_model=ChatResponse)
def chat_with_agent(req: ChatRequest):
    try:
        return agent_service.process_message(req.session_id, req.message)
    except Exception as e:
        print(f"Agent Router Caught Exception: {type(e).__name__} - {str(e)}")
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")

@router.get("/history/{session_id}")
def get_history(session_id: str):
    return agent_service.get_history(session_id)

@router.delete("/history/{session_id}")
def clear_history(session_id: str):
    agent_service.reset_session(session_id)
    return {"status": "cleared"}
