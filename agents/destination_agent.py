# agents/destination_agent.py
class DestinationAgent:
    def suggest_destination(self, mood_or_interest):
        destinations = {
            "relaxation": "Maldives",
            "adventure": "Swiss Alps",
            "culture": "Kyoto, Japan",
            "beach": "Bali, Indonesia"
        }
        destination = destinations.get(mood_or_interest.lower(), "Paris, France")
        print(f"[DestinationAgent] Suggested destination based on '{mood_or_interest}': {destination}")
        return destination
