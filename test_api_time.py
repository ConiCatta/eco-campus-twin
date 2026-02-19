
import requests
import sys

URL = "http://localhost:8000/api/simulate"

def test_hour_simulation(hour, expected_occupancy_zero=False):
    print(f"Testing Hour {hour}...")
    payload = {
        "hour": hour
    }
    try:
        response = requests.post(URL, json=payload, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        timestamp = data.get("timestamp")
        print(f"Response Timestamp: {timestamp}")
        
        expected_time_str = f"{hour:02d}:00:00"
        if timestamp == expected_time_str:
             print(f"PASS: Timestamp matches {expected_time_str}.")
        else:
             print(f"FAIL: Expected {expected_time_str}, got {timestamp}")
             sys.exit(1)

        rooms = data.get("rooms", [])
        if not rooms:
            print("FAIL: No rooms returned.")
            sys.exit(1)
            
        first_room_occupancy = rooms[0]["occupancy"]
        print(f"Occupancy: {first_room_occupancy}")
        
        if expected_occupancy_zero:
            if first_room_occupancy != 0:
                print(f"FAIL: Expected 0 occupancy for hour {hour}, got {first_room_occupancy}")
                sys.exit(1)
            else:
                print("PASS: Occupancy is 0 as expected.")
        else:
            if first_room_occupancy == 0:
                print(f"WARN: Occupancy is 0, which might be random chance or bug for active hour {hour}.")
            else:
                print("PASS: Occupancy > 0.")
        

        temp = data.get("external_temp")
        print(f"Simulated Temp: {temp}")
        
        # Verify strict logic
        if h == 4:
            if temp == 5.0 and occ == 0:
                print("PASS: Night Logic correct (5.0C, 0 Occ)")
            else:
                print(f"FAIL: Night Logic incorrect. Got Temp={temp}, Occ={occ}")
        elif h == 14:
            if temp == 15.0 and occ > 0:
                print("PASS: Day Logic correct (15.0C, >0 Occ)")
            else:
                print(f"FAIL: Day Logic incorrect. Got Temp={temp}, Occ={occ}")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("--- Time Machine Verification ---")
    test_hour_simulation(4, expected_occupancy_zero=True) # Night
    test_hour_simulation(14, expected_occupancy_zero=False) # Day
    print("\nAll tests passed!")
