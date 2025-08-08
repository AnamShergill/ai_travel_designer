# tools.py
import random

def get_flights(destination):
    flights = [
        {"airline": "SkyFly", "price": 500, "duration": "5h"},
        {"airline": "AirZoom", "price": 450, "duration": "6h"},
        {"airline": "FlyHigh", "price": 520, "duration": "5h 30m"}
    ]
    print(f"[Tool] Searching flights to {destination}...")
    return random.choice(flights)

def suggest_hotels(destination):
    hotels = [
        {"name": "Grand Plaza", "price": 120, "rating": 4.5},
        {"name": "Sea View Resort", "price": 150, "rating": 4.8},
        {"name": "City Comfort Inn", "price": 90, "rating": 4.2}
    ]
    print(f"[Tool] Suggesting hotels in {destination}...")
    return random.choice(hotels)
