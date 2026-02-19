import os
import random
import time
from datetime import datetime
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
CITY = os.getenv("OPENWEATHER_API_KEY", "Milan,IT")

def get_external_temperature():
    """
    Fetches the current temperature from OpenWeatherMap API.
    """
    if not API_KEY or API_KEY == "your_api_key_here":
        print("Error: OPENWEATHER_API_KEY not set in .env file.")
        return None

    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data["main"]["temp"]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching temperature: {e}")
        return None

def simulate_occupancy(capacity):
    """
    Simulates room occupancy based on standard working hours (08:00 - 20:00).
    Returns a random number of people between 0 and capacity if open, else 0.
    """
    current_hour = datetime.now().hour
    
    # Campus open between 08:00 and 20:00
    if 8 <= current_hour < 20:
        # Simulate fluctuation (e.g., 20% to 90% full during active hours)
        occupancy = random.randint(int(capacity * 0.2), int(capacity * 0.9))
        return occupancy
    else:
        return 0

def run_simulation():
    print(f"Starting Sensor Simulation for {CITY}...")
    
    # Example usage with dummy capacity
    dummy_capacity = 30
    
    temp = get_external_temperature()
    occupancy = simulate_occupancy(dummy_capacity)
    
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]")
    if temp is not None:
        print(f"External Temperature: {temp}°C")
    else:
        print("External Temperature: N/A")
        
    print(f"Simulated Occupancy (Cap {dummy_capacity}): {occupancy} people")

if __name__ == "__main__":
    # In a real scenario, this might loop or update a twin
    run_simulation()
