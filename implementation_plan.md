# Implementation Plan - Phase 5: React Dashboard

## Goal
Replace the Streamlit dashboard with a professional React + Tailwind CSS dashboard, connected to a FastAPI backend.

## User Review Required
- **Design:** Dark Mode, Glassmorphism, tailored to "Eco-Campus" aesthetics.
- **Tech Stack:** React (Vite), Tailwind CSS, FastAPI, Lucide React (Icons).

## Proposed Changes

### Backend
#### [NEW] [execution/api_server.py](file:///home/coney/Eco-campus/execution/api_server.py)
- **Status:** Created.
- **Functionality:** Exposes `/api/simulate` endpoint to provide status data.

### Frontend
#### [NEW] [eco-dashboard/](file:///home/coney/Eco-campus/eco-dashboard/)
- **Setup:** Initialize with `npm create vite@latest`.
- **Styling:** Install Tailwind CSS, configure `tailwind.config.js`.
- **Components:**
    - `Sidebar.jsx`: Navigation and core controls.
    - `WeatherWidget.jsx`: Displays external temp and time.
    - `KPICard.jsx`: Reusable component for Energy, CO2, Cost.
    - `RoomCard.jsx`: Displays room status with dynamic colors (Red/Green).
    - `DashboardLayout.jsx`: Main grid layout.
- **Logic:**
    - Fetch data from `http://localhost:8000/api/simulate` every 2-5 seconds.
    - "Simulate" switch toggles between `force_empty=True` and `False`.

## Verification Plan
### Automated Tests
- Run backend: `python3 execution/api_server.py` and check `http://localhost:8000/docs`.
- Run frontend: `npm run dev` and verify UI renders.

### Manual Verification
1.  **Dashboard Load:** Verify initial data loads from API.
2.  **Simulation Toggle:** Click "Simulate Weekend" and verify:
    - All rooms turn OFF (Green).
    - Occupancy drops to 0.
    - Energy Saved % increases.
3.  **Responsiveness:** Check layout on different window sizes.
4.  **Aesthetics:** Verify Glassmorphism effect and Dark Mode palette.
