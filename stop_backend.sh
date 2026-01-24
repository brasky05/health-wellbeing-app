#!/bin/bash

# Quick script to stop any backend processes on port 8000

echo "🛑 Stopping backend processes on port 8000..."

# Find processes using port 8000
PIDS=$(lsof -ti:8000 2>/dev/null)

if [ -z "$PIDS" ]; then
    echo "✅ No processes found on port 8000"
else
    # Kill the processes
    kill -9 $PIDS 2>/dev/null
    echo "✅ Stopped processes: $PIDS"
fi

# Also kill any uvicorn/gunicorn processes
pkill -f "uvicorn.*main" 2>/dev/null
pkill -f "gunicorn.*main" 2>/dev/null

echo "✅ Backend stopped"
