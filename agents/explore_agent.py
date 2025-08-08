# agents/explore_agent.py
class ExploreAgent:
    def suggest_activities(self, destination):
        suggestions = {
            "Maldives": ["Scuba diving", "Beach picnic", "Island hopping"],
            "Swiss Alps": ["Skiing", "Snowboarding", "Mountain hiking"],
            "Kyoto, Japan": ["Temple tours", "Tea ceremonies", "Cherry blossom viewing"],
            "Bali, Indonesia": ["Surfing", "Yoga retreat", "Monkey forest tour"],
            "Paris, France": ["Eiffel Tower visit", "Louvre Museum", "Seine River cruise"]
        }
        activities = suggestions.get(destination, ["City tour", "Local cuisine tasting"])
        print(f"[ExploreAgent] Recommended activities in {destination}: {', '.join(activities)}")
        return activities
