import requests
import sys
import json

def test_modes():
    print("Testing LIVE Mode...")
    try:
        res = requests.post("http://localhost:8000/api/simulate", json={"mode": "LIVE"}, timeout=5)
        res.raise_for_status()
        data = res.json()
        print(f"LIVE Response: Temp={data.get('external_temp')}, Occ={data.get('rooms')[0].get('occupancy')}")
        
        # Check if weather is real (not 5.0 or 15.0 fixed)
        # Check if occupancy is > 0 (likely, unless night)
    except Exception as e:
        print(f"LIVE Failed: {e}")

    print("\nTesting ECO Mode...")
    try:
        res = requests.post("http://localhost:8000/api/simulate", json={"mode": "ECO"}, timeout=5)
        res.raise_for_status()
        data = res.json()
        print(f"ECO Response: Temp={data.get('external_temp')}, Occ={data.get('rooms')[0].get('occupancy')}")
        
        # Verify strict ECO
        if data.get('rooms')[0].get('occupancy') == 0:
            print("PASS: ECO Mode enforced 0 Occupancy.")
        else:
            print("FAIL: ECO Mode did NOT enforce 0 Occupancy.")
            
    except Exception as e:
        print(f"ECO Failed: {e}")

if __name__ == "__main__":
    test_modes()
