import json
import os
import random

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
RESTAURANTS_FILE = os.path.join(DATA_DIR, "restaurants.json")
BOOKINGS_FILE = os.path.join(DATA_DIR, "bookings.json")

RESTAURANTS = [
    {"name": "Bella Napoli", "cuisine": "Italian", "desc": "Authentic Neapolitan wood-fired pizza.", "price": "$$"},
    {"name": "Sakura Sushi", "cuisine": "Japanese", "desc": "Premium omakase experience.", "price": "$$$$"},
    {"name": "Curry House", "cuisine": "Indian", "desc": "Spicy and vibrant curries.", "price": "$$"},
    {"name": "El Camino", "cuisine": "Mexican", "desc": "Street tacos and margaritas.", "price": "$"},
    {"name": "Golden Dragon", "cuisine": "Chinese", "desc": "Traditional dim sum and noodles.", "price": "$$"},
    {"name": "Siam Spice", "cuisine": "Thai", "desc": "Aromatic curries and pad thai.", "price": "$$"},
    {"name": "Olive Grove", "cuisine": "Mediterranean", "desc": "Fresh seafood and hummus.", "price": "$$$"},
    {"name": "The Grill", "cuisine": "American", "desc": "Classic steaks and burgers.", "price": "$$$"},
    {"name": "Le Petit Bistro", "cuisine": "French", "desc": "Cozy atmosphere with fine wine.", "price": "$$$$"},
    {"name": "Seoul BBQ", "cuisine": "Korean", "desc": "Interactive table BBQ.", "price": "$$$"},
    {"name": "Pasta e Fagioli", "cuisine": "Italian", "desc": "Hearty homestyle pasta.", "price": "$"},
    {"name": "Kyoto Ramen", "cuisine": "Japanese", "desc": "Rich pork broth ramen.", "price": "$$"},
    {"name": "Taj Mahal", "cuisine": "Indian", "desc": "Elegant dining with tandoori specials.", "price": "$$$"},
    {"name": "Casa del Sol", "cuisine": "Mexican", "desc": "Family recipes and fresh salsa.", "price": "$$"},
    {"name": "Peking Duck House", "cuisine": "Chinese", "desc": "Famous roasted duck.", "price": "$$$$"},
    {"name": "Bangkok Street", "cuisine": "Thai", "desc": "Fast and flavorful street food.", "price": "$"},
    {"name": "Aegean Breeze", "cuisine": "Mediterranean", "desc": "Greek specialties and gyros.", "price": "$$"},
    {"name": "Diner 66", "cuisine": "American", "desc": "Retro diner with milkshakes.", "price": "$"},
    {"name": "Chateau Elegance", "cuisine": "French", "desc": "Michelin-starred tasting menu.", "price": "$$$$"},
    {"name": "Gangnam Style", "cuisine": "Korean", "desc": "Modern fusion and cocktails.", "price": "$$$"}
]

def generate_restaurants():
    restaurants_data = []
    
    for idx, r in enumerate(RESTAURANTS):
        restaurant_id = f"R-{idx+1:03d}"
        rating = round(random.uniform(3.5, 4.9), 1)
        
        reviews = []
        for _ in range(random.randint(1, 4)):
            reviews.append({
                "author": f"User{random.randint(100, 999)}",
                "rating": round(random.uniform(4.0, 5.0), 1),
                "text": "Great food and service!"
            })
            
        data = {
            "id": restaurant_id,
            "name": r["name"],
            "description": r["desc"],
            "address": f"{random.randint(100, 9999)} {r['cuisine']} St, Cityville",
            "cuisine_type": r["cuisine"],
            "price_range": r["price"],
            "rating": rating,
            "operating_hours": "17:00-22:00" if "$$$" in r["price"] else "11:00-22:00",
            "available_tables": {
                "2-seater": random.randint(2, 10),
                "4-seater": random.randint(2, 8),
                "6-seater": random.randint(0, 4),
                "8-seater": random.randint(0, 2)
            },
            "dietary_options": {
                "vegetarian": True,
                "vegan": random.choice([True, False]),
                "gluten_free": random.choice([True, False]),
                "halal": random.choice([True, False])
            },
            "amenities": {
                "parking": random.choice([True, False]),
                "wifi": random.choice([True, False]),
                "outdoor_seating": random.choice([True, False]),
                "live_music": random.choice([True, False]) if "Italian" in r["cuisine"] or "French" in r["cuisine"] else False
            },
            "image_url": f"https://placehold.co/800x600?text={r['name'].replace(' ', '+')}",
            "reviews": reviews,
            "peak_hour_pricing": random.choice([True, False])
        }
        restaurants_data.append(data)
        
    with open(RESTAURANTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(restaurants_data, f, indent=4)
        
    print(f"Generated {len(restaurants_data)} restaurants -> {RESTAURANTS_FILE}")

def generate_bookings():
    # Initialize empty bookings
    with open(BOOKINGS_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f, indent=4)
        
    print(f"Initialized empty bookings -> {BOOKINGS_FILE}")

if __name__ == "__main__":
    generate_restaurants()
    generate_bookings()
    print("Seed data generation complete.")
