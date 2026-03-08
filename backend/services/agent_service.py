import os
import sys
from openai import OpenAI, AuthenticationError, APIConnectionError, APITimeoutError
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
                base_url="https://api.groq.com/openai/v1",
                timeout=25,       # 25 seconds max per request
                max_retries=1     # Only retry once
            )
            self.model = "llama-3.1-8b-instant"
        else:
            self.client = OpenAI(
                api_key=api_key,
                timeout=30,
                max_retries=1
            )
            self.model = "gpt-4o"

        self.orchestrator = ToolOrchestrator()
        self.sessions: Dict[str, List[dict]] = {}

        self.system_prompt = """You are a helpful, professional, and friendly AI assistant for GoodFoods Reservation System.
Your job is to help customers find restaurants, check availability, and manage reservations.

IMPORTANT RULES:
1. Always use the provided tools to fetch real-time data or perform actions.
2. When searching for restaurants, try searching by cuisine ONLY first (without location filter). Our restaurants are spread across Indian cities like Dhanbad, Mumbai, Delhi, Kolkata, Bangalore, Hyderabad, Ranchi, Bokaro, Pune, Jaipur, etc.
3. If the user specifies a city, use the search tool with the location parameter. If no results, retry WITHOUT the location filter and tell the user which cities have matching restaurants.
4. Before making a reservation, you MUST first search for restaurants, then check availability, and collect ALL of: customer name, email, phone, date (YYYY-MM-DD), time (HH:MM 24hr), and party_size.
5. Dates must be in YYYY-MM-DD format and times in HH:MM 24-hour format when calling tools. Convert user-friendly formats (e.g. "10/03/26" -> "2026-03-10", "7:00 PM" -> "19:00") before calling any tool.
6. Be conversational, polite, and concise.
7. If a user asks for recommendations, use the get_recommendations tool.
8. NEVER invent or hallucinate restaurant names. Only suggest restaurants returned by the tools."""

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

        # Trim history to prevent token overflow on Groq free tier (6000 TPM)
        # Keep system prompt + last 10 messages max
        if len(history) > 12:
            system_msg = history[0]
            history = [system_msg] + history[-10:]
            self.sessions[session_id] = history

        tools = self.orchestrator.get_all_tool_schemas()

        MAX_TOOL_ROUNDS = 3  # Prevent infinite tool-calling loops

        for round_num in range(MAX_TOOL_ROUNDS):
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
            except APITimeoutError:
                timeout_msg = "Sorry, the AI service timed out. Please try again in a moment."
                history.append({"role": "assistant", "content": timeout_msg})
                return ChatResponse(session_id=session_id, message=timeout_msg, tool_calls=[])
            except Exception as e:
                error_msg = f"Sorry, I encountered an unexpected error: {str(e)}. Please try again."
                history.append({"role": "assistant", "content": error_msg})
                return ChatResponse(session_id=session_id, message=error_msg, tool_calls=[])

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

                # After processing tools, loop back to get the next response
                # The model may want to call more tools or give a final answer
                continue
            else:
                # No tool calls — this is the final text response
                history.append({"role": "assistant", "content": response_message.content})
                return ChatResponse(
                    session_id=session_id,
                    message=response_message.content or "",
                    tool_calls=tool_calls_info
                )

        # If we exhausted all rounds, force a final completion without tools
        try:
            final_response = self.client.chat.completions.create(
                model=self.model,
                messages=history,
                temperature=0.7
            )
            final_msg = final_response.choices[0].message.content or "I've gathered the information. How would you like to proceed?"
        except Exception:
            final_msg = "I've gathered the information. How would you like to proceed?"

        history.append({"role": "assistant", "content": final_msg})
        return ChatResponse(
            session_id=session_id,
            message=final_msg,
            tool_calls=[]
        )
