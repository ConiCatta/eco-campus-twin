import os
import random
import time
from datetime import datetime
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
CITY = "Milan,IT" # Hardcoded for reliability

def get_real_weather():
    """
    Fetches the current weather data from OpenWeatherMap API for Milan.
    Returns a dict with 'city', 'temp', 'condition', or fallback if failed.
    """
    if not API_KEY:
        print("WARN: No API Key found. Using Fallback.")
        return {"city": "Milan (Sim)", "temp": 12.0, "condition": "Simulated"}
        
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url, timeout=3)
        response.raise_for_status()
        data = response.json()
        return {
            "city": data["name"],
            "temp": data["main"]["temp"],
            "condition": data["weather"][0]["main"]
        }
    except Exception as e:
        print(f"Error fetching weather: {e}")
        # Valid Fallback
        return {"city": "Milan (Offline)", "temp": 10.0, "condition": "N/A"}


def simulate_occupancy(room_capacity: int, force_empty: bool = False) -> int:
    """
    Simulates room occupancy.
    If force_empty is True (ECO Mode), returns 0.
    Otherwise uses randomized logic based on current hour.
    """
    if force_empty:
        return 0
        
    hour = datetime.now().hour
    
    # Campus Hours: 08:00 - 20:00
    if 8 <= hour < 20:
        # Randomized Occupancy
        factor = random.uniform(0.1, 0.9)
        return int(room_capacity * factor)
    else:
        return 0
