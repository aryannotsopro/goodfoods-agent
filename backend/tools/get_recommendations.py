def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "get_recommendations",
            "description": "Gets personalized restaurant recommendations based on occasion, budget, and preferences.",
            "parameters": {
                "type": "object",
                "properties": {
                    "preferences": {"type": "string", "description": "General food preferences or specific cuisines"},
                    "occasion": {"type": "string", "description": "e.g., romantic anniversary, business dinner, casual hangout"},
                    "budget": {"type": "string", "enum": ["$", "$$", "$$$", "$$$$"], "description": "Target price range"}
                },
                "required": ["preferences"]
            }
        }
    }
