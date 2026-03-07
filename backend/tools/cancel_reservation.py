def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "cancel_reservation",
            "description": "Cancels an existing reservation.",
            "parameters": {
                "type": "object",
                "properties": {
                    "booking_id": {"type": "string", "description": "The unique ID of the booking to cancel"},
                    "reason": {"type": "string", "description": "Reason for cancellation"}
                },
                "required": ["booking_id", "reason"]
            }
        }
    }
