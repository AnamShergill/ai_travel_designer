# agents/booking_agent.py
from tools import get_flights, suggest_hotels

class BookingAgent:
    def book_trip(self, destination):
        flight = get_flights(destination)
        hotel = suggest_hotels(destination)

        print(f"[BookingAgent] Booked flight with {flight['airline']} for ${flight['price']}")
        print(f"[BookingAgent] Reserved {hotel['name']} at ${hotel['price']} per night (Rating: {hotel['rating']})")
        
        return {
            "flight": flight,
            "hotel": hotel
        }
