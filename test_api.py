import requests
import sys

URL = "http://localhost:8000/api/agent/chat"
PAYLOAD = {
    "session_id": "debug_session_999",
    "message": "aryanc19444@gmail.com 6299360456 10/02/26 1:00 PM 3"
}

try:
    print(f"Sending request to {URL}...")
    # Seed the session with context so it triggers the booking immediately
    # We first send a search request to set the context
    requests.post(URL, json={"session_id": "debug_session_999", "message": "book table for 3 people at The Rustic Table"})
    
    # Now send the problematic message
    res = requests.post(URL, json=PAYLOAD, timeout=20)
    print(f"Status Code: {res.status_code}")
    print(f"Response Body: {res.text}")
except requests.exceptions.Timeout:
    print("ERROR: VERCEL TIMEOUT ENCOUNTERED (Request exceeded 20 seconds).")
except Exception as e:
    print(f"ERROR: {str(e)}")
