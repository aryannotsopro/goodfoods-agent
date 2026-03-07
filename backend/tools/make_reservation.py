def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "make_reservation",
            "description": "Creates a new reservation for a customer. You MUST have checked availability first and obtained all required details from the customer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "restaurant_id": {"type": "string", "description": "The ID of the restaurant"},
                    "customer_name": {"type": "string", "description": "Full name of the customer"},
                    "customer_email": {"type": "string", "description": "Email address of the customer"},
                    "customer_phone": {"type": "string", "description": "Phone number of the customer"},
                    "date": {"type": "string", "description": "The date for the reservation in YYYY-MM-DD format"},
                    "time": {"type": "string", "description": "The time for the reservation in HH:MM format (24-hour)"},
                    "party_size": {"type": "integer", "description": "Number of people in the party"},
                    "special_requests": {"type": "string", "description": "Any special requests or dietary notes (optional)"}
                },
                "required": ["restaurant_id", "customer_name", "customer_email", "customer_phone", "date", "time", "party_size"]
            }
        }
    }
