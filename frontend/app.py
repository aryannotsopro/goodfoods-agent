import streamlit as st
import requests
import uuid
import json
import os
import time
from components.restaurant_card import render_restaurant_card
from components.booking_card import render_booking_card

# Constants
API_URL = os.getenv("API_URL", "http://localhost:8000/api")

def init_session():
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
    if "messages" not in st.session_state:
        st.session_state.messages = []

def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "assets", "styles.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def display_chat():
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            if msg.get("content"):
                st.markdown(msg["content"])
            
            if msg.get("tool_calls"):
                for tc in msg["tool_calls"]:
                    with st.expander(f"⚙️ Action Executed: {tc['name']}"):
                        try:
                            args_dict = json.loads(tc['arguments'])
                            st.json(args_dict)
                        except:
                            st.write(tc['arguments'])
            
            if msg.get("cards"):
                for c_type, c_data in msg["cards"]:
                    if c_type == "restaurant":
                        render_restaurant_card(c_data)
                    elif c_type == "booking":
                        render_booking_card(c_data)

def main():
    st.set_page_config(page_title="GoodFoods AI", page_icon="🍽️", layout="centered")
    load_css()
    init_session()
    
    with st.sidebar:
        st.header("🍽️ GoodFoods")
        st.write("Your personal AI Reservation Assistant.")
        
        if st.button("🔄 New Conversation", use_container_width=True):
            st.session_state.session_id = str(uuid.uuid4())
            st.session_state.messages = []
            try:
                requests.delete(f"{API_URL}/agent/history/{st.session_state.session_id}")
            except:
                pass
            st.rerun()
            
        st.divider()
        st.subheader("💡 Quick Actions")
        if st.button("🍕 Popular Italian", use_container_width=True):
            st.session_state.quick_action = "Find me popular Italian restaurants."
        if st.button("📅 Availability Tonight", use_container_width=True):
            st.session_state.quick_action = "What's available for tonight for 2 people?"
            
    st.title("GoodFoods Reservation Agent")
    st.caption("Chat with our AI to find the perfect restaurant and book your table.")
    
    display_chat()
    
    prompt = st.chat_input("How can I help you book a table today?")
    
    if hasattr(st.session_state, "quick_action") and st.session_state.quick_action:
        prompt = st.session_state.quick_action
        del st.session_state.quick_action
    
    if prompt:
        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            message_placeholder.markdown("*(Thinking...)*")
            
            try:
                resp = requests.post(f"{API_URL}/agent/chat", json={
                    "session_id": st.session_state.session_id,
                    "message": prompt
                })
                resp.raise_for_status()
                data = resp.json()
                
                cards_to_show = []
                
                if data.get("tool_calls"):
                    for tc in data["tool_calls"]:
                        with st.expander(f"⚙️ Action Executed: {tc['name']}"):
                            try:
                                st.json(json.loads(tc['arguments']))
                            except:
                                st.write(tc['arguments'])
                                
                        if tc.get("result"):
                            try:
                                res_obj = json.loads(tc["result"])
                                if tc['name'] in ['search_restaurants', 'get_recommendations']:
                                    if isinstance(res_obj, list):
                                        for r in res_obj:
                                            cards_to_show.append(("restaurant", r))
                                            render_restaurant_card(r)
                                elif tc['name'] in ['make_reservation', 'modify_reservation', 'get_booking_status']:
                                    if isinstance(res_obj, dict) and "id" in res_obj:
                                        cards_to_show.append(("booking", res_obj))
                                        render_booking_card(res_obj)
                            except Exception:
                                pass
                
                message_placeholder.markdown(data.get("message", ""))
                
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": data.get("message", ""), 
                    "tool_calls": data.get("tool_calls", []), 
                    "cards": cards_to_show
                })
                
            except requests.exceptions.ConnectionError:
                message_placeholder.markdown("⚠️ **Error:** Cannot connect to the backend server. Make sure it's running.")
            except Exception as e:
                message_placeholder.markdown(f"⚠️ **Error:** {str(e)}")

if __name__ == "__main__":
    main()
