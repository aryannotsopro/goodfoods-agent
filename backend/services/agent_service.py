import os
import sys
from openai import OpenAI, AuthenticationError, APIConnectionError
from typing import Dict, List
from ..models.agent import Message, ChatRequest, ChatResponse, ToolCallInfo
from .tool_orchestrator import ToolOrchestrator

# Add root dir to sys.path so config can be imported securely
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
try:
    from config import settings
except ImportError:
    # Dummy fallback for tests if needed
    class Settings:
        openai_api_key = ""
    settings = Settings()

class AgentService:
    def __init__(self):
        api_key = settings.openai_api_key
        
        # Auto-detect Groq API Key (starts with gsk_) for free function calling
        if api_key and api_key.startswith("gsk_"):
            self.client = OpenAI(
                api_key=api_key,
                base_url="https://api.groq.com/openai/v1"
            )
            self.model = "llama-3.3-70b-versatile"
        else:
            self.client = OpenAI(api_key=api_key)
            self.model = "gpt-4o"
            
        self.orchestrator = ToolOrchestrator()
        self.sessions: Dict[str, List[dict]] = {}
        
        self.system_prompt = """You are a helpful, professional, and friendly AI assistant for GoodFoods Reservation System. 
Your job is to help customers find restaurants, check availability, and manage reservations.
Always use the provided tools to fetch real-time data or perform actions.
When searching, if no results are found, suggest relaxing the filters.
Before making a reservation, you MUST check availability and ask for the customer's name, email, phone, date, time, and party size if any are missing.
Be conversational, polite, and concise. Your responses will be displayed in a chat interface.
If a user asks for recommendations, use the get_recommendations tool to curate a customized list."""

    def get_history(self, session_id: str) -> List[dict]:
        if session_id not in self.sessions:
            self.sessions[session_id] = [{"role": "system", "content": self.system_prompt}]
        return self.sessions[session_id]

    def reset_session(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]

    def process_message(self, session_id: str, user_message: str) -> ChatResponse:
        history = self.get_history(session_id)
        
        history.append({"role": "user", "content": user_message})
        
        tools = self.orchestrator.get_all_tool_schemas()
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=history,
                tools=tools,
                tool_choice="auto",
                temperature=0.7
            )
        except (AuthenticationError, APIConnectionError) as e:
            dummy_msg = f"I am currently in Offline Preview mode because a valid API key was not provided (Error: {str(e)}). Please provide a free Groq or OpenAI key in the `.env` file and restart the backend."
            history.append({"role": "assistant", "content": dummy_msg})
            return ChatResponse(session_id=session_id, message=dummy_msg, tool_calls=[])
            
        response_message = response.choices[0].message
        tool_calls_info = []
        
        if response_message.tool_calls:
            assistant_msg = {"role": "assistant"}
            if response_message.content:
                assistant_msg["content"] = response_message.content
            
            assistant_msg["tool_calls"] = [
                {
                    "id": tc.id,
                    "type": tc.type,
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments
                    }
                } for tc in response_message.tool_calls
            ]
            history.append(assistant_msg)
            
            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                arguments = tool_call.function.arguments
                
                tool_calls_info.append(ToolCallInfo(
                    id=tool_call.id,
                    name=function_name,
                    arguments=arguments
                ))
                
                function_response = self.orchestrator.execute_tool(function_name, arguments)
                
                history.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": function_name,
                    "content": function_response
                })
                
            second_response = self.client.chat.completions.create(
                model=self.model,
                messages=history,
                temperature=0.7
            )
            
            final_message = second_response.choices[0].message
            history.append({"role": "assistant", "content": final_message.content})
            
            return ChatResponse(
                session_id=session_id,
                message=final_message.content or "",
                tool_calls=tool_calls_info
            )
        else:
            history.append({"role": "assistant", "content": response_message.content})
            return ChatResponse(
                session_id=session_id,
                message=response_message.content or "",
                tool_calls=[]
            )
