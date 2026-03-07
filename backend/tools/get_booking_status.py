def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "get_booking_status",
            "description": "Returns the details and current status of a booking by its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "booking_id": {"type": "string", "description": "The unique ID of the booking"}
                },
                "required": ["booking_id"]
            }
        }
    }
