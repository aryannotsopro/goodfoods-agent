def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "check_availability",
            "description": "Checks if a restaurant has available tables for a specific date, time, and party size. Always call this before making a reservation.",
            "parameters": {
                "type": "object",
                "properties": {
                    "restaurant_id": {
                        "type": "string",
                        "description": "The unique ID of the restaurant (e.g., R-001)"
                    },
                    "date": {
                        "type": "string",
                        "description": "The date for the reservation in YYYY-MM-DD format"
                    },
                    "time": {
                        "type": "string",
                        "description": "The time for the reservation in HH:MM format (24-hour)"
                    },
                    "party_size": {
                        "type": "integer",
                        "description": "Number of people in the party"
                    }
                },
                "required": ["restaurant_id", "date", "time", "party_size"]
            }
        }
    }
