from datetime import datetime
from data import eco_campus_twin
from sensor_simulation import simulate_occupancy, get_external_temperature

def optimize_campus():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Starting Twin Optimization...")

    # 1. Get External Data
    temp = get_external_temperature()
    if temp is None:
        print("Warning: External temperature unavailable. Using fallback (22.0°C).")
        temp = 22.0
    
    print(f"External Temperature: {temp}°C")

    total_rooms = len(eco_campus_twin["classrooms"])
    baseline_energy = total_rooms * 1.0  # Assume 1 unit per room if ALL ON
    current_energy = 0.0

    print("-" * 40)
    print(f"{'Room':<10} | {'Occ':<5} | {'HVAC Status':<12} | {'Reason'}")
    print("-" * 40)

    # 2. Iterate Logic
    for room in eco_campus_twin["classrooms"]:
        # Simulate real-time occupancy
        occupancy = simulate_occupancy(room["capacity"])
        
        # Decision Logic
        hvac_status = "ON"
        reason = "Standard Operation"

        is_comfortable_outside = 18.0 <= temp <= 25.0

        if occupancy == 0:
            hvac_status = "OFF"
            reason = "Room Empty"
        elif occupancy < 5 and is_comfortable_outside:
            hvac_status = "OFF"
            reason = "Low Occ & Comfort Temp"
        
        # Calculate Energy
        if hvac_status == "ON":
            current_energy += 1.0

        print(f"{room['name']:<10} | {occupancy:<5} | {hvac_status:<12} | {reason}")

    # 3. Calculate Savings
    saved_energy = baseline_energy - current_energy
    savings_pct = (saved_energy / baseline_energy) * 100

    print("-" * 40)
    print(f"Baseline Energy (All ON): {baseline_energy} units")
    print(f"Optimized Energy:         {current_energy} units")
    print(f"Energy Saved:             {saved_energy} units ({savings_pct:.1f}%)")
    print("-" * 40)

if __name__ == "__main__":
    optimize_campus()
