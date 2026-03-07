def get_schema():
    return {
        "type": "function",
        "function": {
            "name": "search_restaurants",
            "description": "Searches for restaurants based on criteria such as cuisine, location, price range, rating, and dietary options. Use this tool when the user is looking for a place to eat.",
            "parameters": {
                "type": "object",
                "properties": {
                    "cuisine": {"type": "string", "description": "Type of cuisine (e.g., Italian, Japanese, Indian)"},
                    "location": {"type": "string", "description": "Location or neighborhood (e.g., Downtown, Street name)"},
                    "price_range": {"type": "string", "enum": ["$", "$$", "$$$", "$$$$"], "description": "Price range from $ to $$$$"},
                    "rating_min": {"type": "number", "description": "Minimum rating out of 5.0"},
                    "dietary_options": {
                        "type": "array",
                        "items": {"type": "string", "enum": ["vegetarian", "vegan", "gluten-free", "halal"]},
                        "description": "List of required dietary options"
                    }
                }
            }
        }
    }
