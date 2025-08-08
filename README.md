# 🌍 AI Travel Designer Agent

## 🧠 What It Does
The **AI Travel Designer Agent** helps you plan a full travel experience by coordinating between multiple specialized agents.  
It recommends destinations, books flights and hotels (mock simulation), and suggests activities, attractions, and food options.

---

## 🚀 Features
- **Destination Suggestions** based on mood or interests.
- **Mock Flight & Hotel Booking** simulation.
- **Explore Mode**: Get attractions, activities, and local cuisine suggestions.
- **Multi-Agent Handoff** between:
  - **DestinationAgent** – Finds the perfect place to visit.
  - **BookingAgent** – Simulates travel bookings for flights & hotels.
  - **ExploreAgent** – Suggests attractions and food.

---

## ⚙️ Tech Stack
- **Python 3.10+**
- **OpenAI Agent SDK** *(future-ready for AI integration)*
- **Custom Tools** for mock data generation:
  - `get_flights()`
  - `suggest_hotels()`

---

## 📂 Project Structure
- ai_travel_designer/
- runner.py # Handles running and switching between agents
- tools.py # Contains custom tool functions (get_flights, suggest_hotels)
- agents/
- init.py # Initializes the agents package
- destination_agent.py # Suggests travel destinations
- booking_agent.py # Simulates bookings for flights & hotels
- explore_agent.py # Recommends attractions & food
- main.py # Entry point to run the program

- 
---

## 🛠 Installation
1. **Clone the repository**
```bash
git clone https://github.com/your-username/ai-travel-designer.git
cd ai-travel-designer
