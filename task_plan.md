# Protocol Zero: Task Plan

## Phases
1. **Initialization:** Set up project memory and core documentation.
2. **Execution:** Build specific components based on user input.
3. **Verification:** Ensure deterministic behavior and self-healing.

## Goals
- Establish a robust, self-healing automation system.
- Implement the "Eco Campus Twin" data structure.

## Checklist
- [x] Initialize project memory
- [x] Create task_plan.md
- [x] Create findings.md
- [x] Initialize gemini.md
- [ ] Receive build instructions
- [ ] Phase 2: Virtual IoT
    - [ ] Create `execution` folder
    - [x] Create `sensor_simulation.py` (Occupancy logic + OpenWeatherMap API)
    - [x] Create `.env.example`
- [ ] Phase 3: Optimization Logic
    - [x] Create `execution/data.py` (Eco Campus Twin Structure)
    - [x] Create `execution/twin_optimizer.py` (HVAC optimization & energy calculation)
- [ ] Phase 4: Dashboard UI
    - [x] Create `dashboard.py` (Streamlit implementation)
    - [x] Implement Sidebar Controls (Time & Force Empty)
    - [x] Visualize Metrics & HVAC Status
- [ ] Phase 5: Advanced UI & API (React + FastAPI)
    - [x] Create `api_server.py` (FastAPI Backend)
    - [x] Initialize React Project (`eco-dashboard`)
    - [x] Implement Glassmorphism UI & Components
    - [x] Integrate Frontend with Backend
