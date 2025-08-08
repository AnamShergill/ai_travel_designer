# runner.py
from agents.destination_agent import DestinationAgent
from agents.booking_agent import BookingAgent
from agents.explore_agent import ExploreAgent

class TravelRunner:
    def __init__(self):
        self.destination_agent = DestinationAgent()
        self.booking_agent = BookingAgent()
        self.explore_agent = ExploreAgent()

    def run(self, mood_or_interest):
        # Step 1: Destination suggestion
        destination = self.destination_agent.suggest_destination(mood_or_interest)
        
        # Step 2: Book trip
        booking_details = self.booking_agent.book_trip(destination)
        
        # Step 3: Suggest activities
        activities = self.explore_agent.suggest_activities(destination)

        return {
            "destination": destination,
            "booking": booking_details,
            "activities": activities
        }
