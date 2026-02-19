import streamlit as st
import datetime
import random
import os
import sys

# Ensure execution folder is in path to import modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'execution'))

from data import eco_campus_twin
from sensor_simulation import get_external_temperature

# Page Config
st.set_page_config(page_title="Eco Campus Twin", layout="wide")

# Title
st.title("🌱 Eco Campus Twin Dashboard")

# --- SIDEBAR CONTROLS ---
st.sidebar.header("Simulation Controls")

# 1. Time Simulation
current_hour = st.sidebar.slider("Current Hour (0-23)", 0, 23, datetime.datetime.now().hour)

# 2. Force Empty Room
force_empty_room_1 = st.sidebar.checkbox("Force Aula 1 Empty (Simulate Cancellation)")

# --- MAIN LOGIC ---

# Fetch Temperature
# Use session state to avoid re-fetching on every interaction if desired, 
# but for now we fetch live or use fallback.
temp = get_external_temperature()
if temp is None:
    st.warning("⚠️ External API Unavailable. Using fallback temperature.")
    temp = 22.0

col1, col2 = st.columns(2)
col1.metric("External Temperature", f"{temp}°C")
col1.metric("Simulated Time", f"{current_hour}:00")

# Optimization Logic RE-IMPLEMENTED here to support specific dashboard controls
# (Alternatively, we could refactor optimizer to accept arguments)

total_rooms = len(eco_campus_twin["classrooms"])
baseline_energy = total_rooms * 1.0
current_energy = 0.0

room_data = []

for room in eco_campus_twin["classrooms"]:
    # 1. Occupancy Logic
    # Default capacity-based random occupancy logic from sensor_simulation, adapted for slider
    if 8 <= current_hour < 20:
        occupancy = random.randint(int(room["capacity"] * 0.2), int(room["capacity"] * 0.9))
    else:
        occupancy = 0
    
    # Override for Aula 1
    if room["id"] == "aula_01" and force_empty_room_1:
        occupancy = 0

    # 2. HVAC Decision
    hvac_status = "ON"
    reason = "Standard Operation"
    is_comfortable_outside = 18.0 <= temp <= 25.0

    if occupancy == 0:
        hvac_status = "OFF"
        reason = "Room Empty"
    elif occupancy < 5 and is_comfortable_outside:
        hvac_status = "OFF"
        reason = "Low Occ & Comfort Temp"
    
    # 3. Energy Calc
    if hvac_status == "ON":
        current_energy += 1.0

    room_data.append({
        "Room": room["name"],
        "Occupancy": occupancy,
        "Capacity": room["capacity"],
        "HVAC Status": hvac_status,
        "Reason": reason
    })

# Metrics
saved_energy = baseline_energy - current_energy
savings_pct = (saved_energy / baseline_energy) * 100

col2.metric("Energy Consumption", f"{current_energy} / {baseline_energy} units")
col2.metric("Energy Saved", f"{savings_pct:.1f}%", delta=f"{saved_energy} units")

# --- VISUALIZATION ---
st.subheader("Room Status")

# Highlighting
def highlight_hvac(val):
    color = 'red' if val == 'ON' else 'green'
    return f'color: {color}; font-weight: bold'

import pandas as pd
df = pd.DataFrame(room_data)

# Appy styling
st.dataframe(df.style.applymap(highlight_hvac, subset=['HVAC Status']), use_container_width=True)

# Footer
st.markdown("---")
st.caption("Eco Campus Twin • BLAST Automation Framework")
