#!/bin/bash

# Kill any existing processes on ports 8000 (API) or 5173 (Vite)
fuser -k 8000/tcp 2>/dev/null
fuser -k 5173/tcp 2>/dev/null

echo "🌱 Starting Eco-Campus Twin System..."

# Start Backend
echo "Starting FastAPI Backend..."
cd execution
python3 api_server.py > ../backend.log 2>&1 &
BACKEND_PID=$!
cd ..
echo "Backend running (PID: $BACKEND_PID). Logs at backend.log"

# Wait for backend to initialize
sleep 2

# Start Frontend
echo "Starting React Dashboard..."
cd eco-dashboard
npm run dev

# Cleanup on exit
trap "kill $BACKEND_PID" EXIT
