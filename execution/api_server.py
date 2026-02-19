from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import sys
import os
import random
from typing import List, Optional

# Ensure we can import local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data import eco_campus_twin
from sensor_simulation import get_external_temperature, simulate_occupancy

app = FastAPI(title="Eco Campus Twin API")

# Enable CORS (still useful if developing, but less critical for same-origin)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files (if we had assets, but we just need root mainly)
# app.mount("/static", StaticFiles(directory="static"), name="static")


class SimulationParams(BaseModel):
    time_modifier: int = 0  # Hour offset or specific hour
    force_empty: bool = False
    use_manual_time: bool = False
    manual_hour: int = 12

class RoomStatus(BaseModel):
    id: str
    name: str
    capacity: int
    occupancy: int
    hvac_status: str
    reason: str
    temperature: float = 22.0 # Internal temp simulation

class DashboardData(BaseModel):
    external_temp: float
    total_energy: float
    baseline_energy: float
    energy_saved: float
    saved_pct: float
    co2_saved: float # Estimated 0.233 kg CO2 per kWh (using unit as kWh for simplicity)
    cost_saved: float # Estimated 0.25 EUR per kWh
    rooms: List[RoomStatus]
    timestamp: str

@app.post("/api/simulate", response_model=DashboardData)
async def get_simulation_data(params: SimulationParams):
    # 1. Determine Time
    if params.use_manual_time:
        current_hour = params.manual_hour
    else:
        import datetime
        current_hour = datetime.datetime.now().hour

    # 2. Get External Data
    temp = get_external_temperature()
    if temp is None:
        temp = 22.0 # Fallback

    # 3. Optimize & Calculate
    total_rooms = len(eco_campus_twin["classrooms"])
    baseline_energy = total_rooms * 1.0 # 1 Unit per room (e.g. 1 kWh)
    current_energy = 0.0
    
    rooms_data = []

    for room in eco_campus_twin["classrooms"]:
        # Occupancy Logic
        if 8 <= current_hour < 20:
            if params.force_empty:
                occupancy = 0
            else:
                 # Deterministic seed based on room id + hour for stability in UI if needed, 
                 # but random is fine for "live" feel.
                occupancy = random.randint(int(room["capacity"] * 0.2), int(room["capacity"] * 0.9))
        else:
            occupancy = 0

        # Special override if specific room shutdown logic was needed, but 'force_empty' covers global "Weekend/Empty" scenario
        # If we wanted just Aula 1 empty like before:
        # if room["id"] == "aula_01" and params.force_aula1_empty: ... 
        # But requirements say "Switch betwen Full and Weekend/Empty".
        
        # HVAC Logic
        hvac_status = "ON"
        reason = "Standard Operation"
        is_comfortable_outside = 18.0 <= temp <= 25.0

        if occupancy == 0:
            hvac_status = "OFF"
            reason = "Room Empty"
        elif occupancy < 5 and is_comfortable_outside:
            hvac_status = "OFF"
            reason = "Low Occ & Comfort Temp"
        
        if hvac_status == "ON":
            current_energy += 1.0

        rooms_data.append(RoomStatus(
            id=room["id"],
            name=room["name"],
            capacity=room["capacity"],
            occupancy=occupancy,
            hvac_status=hvac_status,
            reason=reason,
            temperature=21.0 if hvac_status == "ON" else temp # Simple internal temp logic
        ))

    saved_energy = baseline_energy - current_energy
    
    # Estimates
    co2_saved = saved_energy * 0.233 # kg
    cost_saved = saved_energy * 0.25 # EUR

    import datetime
    return DashboardData(
        external_temp=temp,
        total_energy=current_energy,
        baseline_energy=baseline_energy,
        energy_saved=saved_energy,
        saved_pct=(saved_energy / baseline_energy * 100) if baseline_energy > 0 else 0,
        co2_saved=round(co2_saved, 2),
        cost_saved=round(cost_saved, 2),
        rooms=rooms_data,
        timestamp=datetime.datetime.now().strftime("%H:%M:%S")
    )

@app.get("/")
async def read_index():
    return FileResponse(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'index.html'))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
