#!/bin/bash

# Quick script to stop any frontend processes on port 3000

echo "🛑 Stopping frontend processes on port 3000..."

# Find processes using port 3000
PIDS=$(lsof -ti:3000 2>/dev/null)

if [ -z "$PIDS" ]; then
    echo "✅ No processes found on port 3000"
else
    # Kill the processes
    kill -9 $PIDS 2>/dev/null
    echo "✅ Stopped processes: $PIDS"
fi

# Also kill any react-scripts processes
pkill -f "react-scripts" 2>/dev/null

echo "✅ Frontend stopped"
