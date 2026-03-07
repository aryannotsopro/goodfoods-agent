def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "get_restaurant_details",
            "description": "Get detailed information about a specific restaurant including its operating hours, available tables, amenities, and reviews.",
            "parameters": {
                "type": "object",
                "properties": {
                    "restaurant_id": {
                        "type": "string",
                        "description": "The unique ID of the restaurant (e.g., R-001)"
                    }
                },
                "required": ["restaurant_id"]
            }
        }
    }
