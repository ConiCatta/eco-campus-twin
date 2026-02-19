from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import sys
import os
import random
from typing import List, Optional
import datetime

# Ensure we can import local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data import eco_campus_twin
from sensor_simulation import simulate_occupancy, get_real_weather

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
    mode: str = "LIVE" # "LIVE" or "ECO"

class RoomStatus(BaseModel):
    id: str
    name: str
    capacity: int
    occupancy: int
    hvac_status: str
    reason: str
    temperature: float = 22.0

class RealWeather(BaseModel):
    city: str
    temp: float
    condition: str

class DashboardData(BaseModel):
    external_temp: float
    real_weather: Optional[RealWeather] = None
    total_energy: float
    baseline_energy: float 
    energy_saved: float
    saved_pct: float
    co2_saved: float 
    cost_saved: float
    rooms: List[RoomStatus]
    timestamp: str 

@app.post("/api/simulate", response_model=DashboardData)
async def get_simulation_data(params: SimulationParams = SimulationParams()):
    """
    Returns Digital Twin status based on Mode (LIVE / ECO).
    LIVE: Real Weather + Random/Real-Time Occupancy.
    ECO: Real Weather + 0 Occupancy + HVAC OFF.
    """
    # 1. Logic Setup
    is_eco_mode = params.mode == "ECO"
    
    # 2. External Data (Real Weather)
    weather_data = get_real_weather()
    external_temp = weather_data["temp"]
    
    # 3. Simulate Rooms
    current_energy = 0.0
    baseline_energy = 0.0
    rooms_data = []

    for room in eco_campus_twin["classrooms"]:
        # Occupancy
        # In ECO mode, force empty. In LIVE, use simulation (randomized realistic)
        # Note: input to simulate_occupancy matches sensor_simulation.py definition
        occupancy = simulate_occupancy(room["capacity"], force_empty=is_eco_mode)
            
        # HVAC & Energy Logic
        # Baseline: 1.0 kWh per room
        room_baseline = 1.0 
        
        hvac_status = "ON"
        reason = "System Live"
        room_energy = 1.0 
        room_temp = 21.0
        
        if occupancy == 0:
            hvac_status = "OFF"
            reason = "Eco-Save: Empty"
            room_energy = 0.0
            # Temp Logic: drifting towards external
            if external_temp < 18:
                room_temp = 18.0
            elif external_temp > 26:
                room_temp = 26.0
            else:
                room_temp = external_temp
                
        elif is_eco_mode:
            # Explicit override
            hvac_status = "OFF"
            reason = "ECO-MODE FORCED"
            room_energy = 0.0
            room_temp = 18.0 
            
        else:
            # LIVE & Occupied
            hvac_status = "ON"
            reason = "Comfort Control"
            # Optimization: 5% savings
            savings_factor = 0.05
            room_energy = room_baseline * (1.0 - savings_factor)
            room_temp = 22.0 

        current_energy += room_energy
        baseline_energy += room_baseline

        rooms_data.append(RoomStatus(
            id=room["id"],
            name=room["name"],
            capacity=room["capacity"],
            occupancy=occupancy,
            hvac_status=hvac_status,
            reason=reason,
            temperature=round(room_temp, 1)
        ))
    
    # Calculate Totals
    saved_energy = baseline_energy - current_energy
    
    return DashboardData(
        external_temp=external_temp,
        real_weather=RealWeather(**weather_data),
        total_energy=round(current_energy, 2),
        baseline_energy=round(baseline_energy, 2),
        energy_saved=round(saved_energy, 2),
        saved_pct=round((saved_energy / baseline_energy * 100) if baseline_energy > 0 else 0, 1),
        co2_saved=round(saved_energy * 0.233, 2),
        cost_saved=round(saved_energy * 0.25, 2),
        rooms=rooms_data,
        timestamp=datetime.datetime.now().strftime("%H:%M:%S")
    )

@app.get("/")
async def read_index():
    return FileResponse(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'index.html'))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
