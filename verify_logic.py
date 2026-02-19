
import requests
import json
import math

def get_offset(hour):
     val = math.sin((hour - 8) * math.pi / 12)
     return -2.5 + 5.5 * val

def verify():
    print("--- Verifying Logic ---")
    
    # 1. Fetch Data
    try:
        # Simulate Peak Hour (14:00)
        res_peak = requests.post("http://localhost:8000/api/simulate", json={"hour": 14})
        data_peak = res_peak.json()
        
        # Simulate Night Hour (04:00)
        res_night = requests.post("http://localhost:8000/api/simulate", json={"hour": 4})
        data_night = res_night.json()
        
        real_temp = data_peak["real_weather"]["temp"]
        sim_temp_peak = data_peak["external_temp"]
        sim_temp_night = data_night["external_temp"]
        
        print(f"Real Temp: {real_temp}")
        print(f"Sim Peak (14:00): {sim_temp_peak}")
        print(f"Sim Night (04:00): {sim_temp_night}")
        
        # Verify Math
        # My python logic: T_sim = T_real + (Offset(h) - Offset(h_now))
        # But here I am calling the API which uses the server's time for h_now.
        # I can't easily check the exact math without knowing server's h_now, 
        # BUT I can check the difference between Sim Peak and Sim Night.
        # Diff = (T_real + Offset(14) - Offset(now)) - (T_real + Offset(4) - Offset(now))
        # Diff = Offset(14) - Offset(4)
        # Offset(14) = -2.5 + 5.5*(1) = 3.0
        # Offset(4) = -2.5 + 5.5*(-0.866) ... wait 4-8 = -4. -4pi/12 = -pi/3. sin(-pi/3) = -0.866.
        # Offset(4) = -2.5 + 5.5*(-0.866) = -2.5 - 4.76 = -7.26.
        # Expected Diff = 3.0 - (-7.26) = 10.26 deg.
        
        diff = sim_temp_peak - sim_temp_night
        print(f"Difference (Peak - Night): {diff:.2f} (Expected ~10-11)")
        
        if 9.0 < diff < 12.0:
            print("PASS: Temperature difference is realistic.")
        else:
            print("FAIL: Temperature difference out of range.")
            
        # Verify Savings
        # Night: Occupancy likely 0. Savings should be room_baseline - 0 = room_baseline.
        # Savings Pct should be 100% (if baseline_energy > 0).
        # Wait, if all rooms are empty, current_energy = 0.
        # saved_energy = baseline - 0 = baseline.
        # saved_pct = 100%.
        
        print(f"Night Savings: {data_night['saved_pct']}%")
        if data_night['saved_pct'] == 100:
             print("PASS: 100% savings at night.")
        else:
             print(f"FAIL: Night savings {data_night['saved_pct']}% (Expected 100%)")
             
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    verify()
