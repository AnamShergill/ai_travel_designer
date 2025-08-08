# main.py
from runner import TravelRunner

if __name__ == "__main__":
    print("=== AI Travel Designer Agent ===")
    mood = input("What's your travel mood or interest? (Relaxation, Adventure, Culture, Beach): ")

    runner = TravelRunner()
    trip_plan = runner.run(mood)

    print("\n=== Your Travel Plan ===")
    print(f"Destination: {trip_plan['destination']}")
    print(f"Flight: {trip_plan['booking']['flight']}")
    print(f"Hotel: {trip_plan['booking']['hotel']}")
    print(f"Activities: {trip_plan['activities']}")
