#!/bin/bash

# Stop both backend and frontend

echo "🛑 Stopping all services..."
echo ""

# Stop backend
echo "Stopping backend (port 8000)..."
PIDS_8000=$(lsof -ti:8000 2>/dev/null)
if [ -z "$PIDS_8000" ]; then
    echo "✅ No backend processes found"
else
    kill -9 $PIDS_8000 2>/dev/null
    echo "✅ Stopped backend processes: $PIDS_8000"
fi
pkill -f "uvicorn.*main" 2>/dev/null
pkill -f "gunicorn.*main" 2>/dev/null

echo ""

# Stop frontend
echo "Stopping frontend (port 3000)..."
PIDS_3000=$(lsof -ti:3000 2>/dev/null)
if [ -z "$PIDS_3000" ]; then
    echo "✅ No frontend processes found"
else
    kill -9 $PIDS_3000 2>/dev/null
    echo "✅ Stopped frontend processes: $PIDS_3000"
fi
pkill -f "react-scripts" 2>/dev/null

echo ""
echo "✅ All services stopped"
