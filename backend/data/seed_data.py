import json
import os
import random

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
RESTAURANTS_FILE = os.path.join(DATA_DIR, "restaurants.json")
BOOKINGS_FILE = os.path.join(DATA_DIR, "bookings.json")

# Realistic Indian cities for seed data
CITIES = [
    "Dhanbad", "Dhanbad", "Dhanbad",   # Multiple restaurants in Dhanbad
    "Mumbai", "Mumbai", "Delhi", "Delhi",
    "Kolkata", "Kolkata", "Bangalore",
    "Hyderabad", "Chennai", "Pune",
    "Jaipur", "Ranchi", "Bokaro",
    "Patna", "Lucknow", "Ahmedabad", "Goa"
]

STREETS = [
    "MG Road", "Station Road", "Market Street", "Ring Road",
    "Gandhi Chowk", "Nehru Place", "Civil Lines", "Mall Road",
    "Park Street", "Brigade Road", "Anna Salai", "FC Road",
    "MI Road", "Hazaribagh Road", "City Center", "Sector 17",
    "Connaught Place", "CG Road", "Beach Road", "Linking Road"
]

RESTAURANTS = [
    {"name": "Spice Garden",       "cuisine": "Indian",         "desc": "Authentic North Indian thali and tandoori specialties.", "price": "$$"},
    {"name": "The Rustic Table",   "cuisine": "Indian",         "desc": "Farm-to-table Indian fusion with a modern twist.", "price": "$$$"},
    {"name": "Curry Leaf",         "cuisine": "Indian",         "desc": "South Indian dosas, idlis, and vibrant curries.", "price": "$"},
    {"name": "Bella Napoli",       "cuisine": "Italian",        "desc": "Authentic Neapolitan wood-fired pizza.", "price": "$$"},
    {"name": "Sakura Sushi",       "cuisine": "Japanese",       "desc": "Premium omakase experience.", "price": "$$$$"},
    {"name": "Biryani House",      "cuisine": "Indian",         "desc": "Hyderabadi dum biryani and kebabs.", "price": "$$"},
    {"name": "El Camino",          "cuisine": "Mexican",        "desc": "Street tacos and margaritas.", "price": "$"},
    {"name": "Golden Dragon",      "cuisine": "Chinese",        "desc": "Traditional dim sum and hakka noodles.", "price": "$$"},
    {"name": "Siam Spice",         "cuisine": "Thai",           "desc": "Aromatic curries and pad thai.", "price": "$$"},
    {"name": "Olive Grove",        "cuisine": "Mediterranean",  "desc": "Fresh seafood and hummus.", "price": "$$$"},
    {"name": "The Grill House",    "cuisine": "American",       "desc": "Classic steaks and gourmet burgers.", "price": "$$$"},
    {"name": "Le Petit Bistro",    "cuisine": "French",         "desc": "Cozy atmosphere with fine wine.", "price": "$$$$"},
    {"name": "Seoul BBQ",          "cuisine": "Korean",         "desc": "Interactive tableside BBQ.", "price": "$$$"},
    {"name": "Tandoor Nights",     "cuisine": "Indian",         "desc": "Charcoal-grilled kebabs and naan.", "price": "$$"},
    {"name": "Kyoto Ramen",        "cuisine": "Japanese",       "desc": "Rich tonkotsu ramen bowls.", "price": "$$"},
    {"name": "Taj Mahal Palace",   "cuisine": "Indian",         "desc": "Elegant dining with tandoori specials and live music.", "price": "$$$"},
    {"name": "Wok On Fire",        "cuisine": "Chinese",        "desc": "Sizzling Indo-Chinese street food.", "price": "$"},
    {"name": "Chaat Corner",       "cuisine": "Indian",         "desc": "Pani puri, samosa chaat, and street food delights.", "price": "$"},
    {"name": "Aegean Breeze",      "cuisine": "Mediterranean",  "desc": "Greek gyros and falafel wraps.", "price": "$$"},
    {"name": "Mughlai Darbar",     "cuisine": "Indian",         "desc": "Royal Mughlai cuisine with rich gravies.", "price": "$$$"}
]

def generate_restaurants():
    restaurants_data = []

    for idx, r in enumerate(RESTAURANTS):
        restaurant_id = f"R-{idx+1:03d}"
        rating = round(random.uniform(3.5, 4.9), 1)
        city = CITIES[idx % len(CITIES)]
        street = STREETS[idx % len(STREETS)]

        reviews = []
        for _ in range(random.randint(2, 5)):
            reviews.append({
                "author": f"User{random.randint(100, 999)}",
                "rating": round(random.uniform(3.5, 5.0), 1),
                "text": random.choice([
                    "Amazing food, will come again!",
                    "Great ambiance and friendly staff.",
                    "Loved the flavors, highly recommended.",
                    "Good value for money.",
                    "Excellent service and delicious dishes.",
                    "A hidden gem! Must try the specials.",
                ])
            })

        data = {
            "id": restaurant_id,
            "name": r["name"],
            "description": r["desc"],
            "address": f"{random.randint(10, 999)} {street}, {city}",
            "cuisine_type": r["cuisine"],
            "price_range": r["price"],
            "rating": rating,
            "operating_hours": "17:00-23:00" if "$$$" in r["price"] else "11:00-23:00",
            "available_tables": {
                "2-seater": random.randint(3, 10),
                "4-seater": random.randint(3, 8),
                "6-seater": random.randint(1, 4),
                "8-seater": random.randint(1, 2)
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
                "live_music": random.choice([True, False]) if r["cuisine"] in ["Indian", "Italian", "French"] else False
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
    with open(BOOKINGS_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f, indent=4)

    print(f"Initialized empty bookings -> {BOOKINGS_FILE}")

if __name__ == "__main__":
    generate_restaurants()
    generate_bookings()
    print("Seed data generation complete.")
