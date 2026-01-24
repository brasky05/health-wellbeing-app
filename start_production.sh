#!/bin/bash

# Production startup script
# This script starts the production-ready backend

echo "🚀 Starting Health & Well-being API (Production Mode)"
echo ""

# Check if .env.production exists
if [ ! -f "backend/.env.production" ]; then
    echo "⚠️  Warning: backend/.env.production not found"
    echo "   Using .env if available, or environment variables"
    echo ""
fi

# Activate virtual environment
cd backend
source venv/bin/activate

# Check if main_prod.py exists
if [ ! -f "main_prod.py" ]; then
    echo "❌ Error: main_prod.py not found"
    echo "   Using main.py instead (development mode)"
    APP_FILE="main:app"
else
    APP_FILE="main_prod:app"
    echo "✅ Using production configuration (main_prod.py)"
fi

echo ""
echo "Starting server with Gunicorn..."
echo "API will be available at http://localhost:8000"
echo "Health check: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop"
echo ""

# Start with Gunicorn (production server)
gunicorn $APP_FILE \
    -w 4 \
    -k uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8000 \
    --access-logfile - \
    --error-logfile - \
    --log-level info
