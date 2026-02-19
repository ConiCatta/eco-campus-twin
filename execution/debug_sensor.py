from sensor_simulation import get_real_weather, simulate_occupancy

print("Testing get_real_weather...")
try:
    w = get_real_weather()
    print(f"Weather: {w}")
except Exception as e:
    print(f"Weather FAIL: {e}")

print("\nTesting simulate_occupancy...")
try:
    occ = simulate_occupancy(30, force_empty=False)
    print(f"Occupancy (LIVE): {occ}")
    occ_eco = simulate_occupancy(30, force_empty=True)
    print(f"Occupancy (ECO): {occ_eco}")
except Exception as e:
    print(f"Occupancy FAIL: {e}")
