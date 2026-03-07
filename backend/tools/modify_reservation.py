def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "modify_reservation",
            "description": "Modifies an existing reservation. You MUST check availability for the new time/date/party size before calling this.",
            "parameters": {
                "type": "object",
                "properties": {
                    "booking_id": {"type": "string", "description": "The unique ID of the booking to modify"},
                    "new_date": {"type": "string", "description": "The new date for the reservation in YYYY-MM-DD format (optional)"},
                    "new_time": {"type": "string", "description": "The new time for the reservation in HH:MM format (optional)"},
                    "new_party_size": {"type": "integer", "description": "The new number of people in the party (optional)"}
                },
                "required": ["booking_id"]
            }
        }
    }
