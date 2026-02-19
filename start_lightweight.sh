#!/bin/bash

# Kill any existing processes on port 8000
fuser -k 8000/tcp 2>/dev/null

echo "🌱 Starting Eco-Campus Twin (Lightweight)..."
echo "Starting FastAPI Server..."

cd execution
# Python unbuffered output to see logs immediately
python3 -u api_server.py
