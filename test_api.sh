#!/bin/bash

# Quick API test script
# Make sure your backend is running on port 8000

echo "🧪 Testing Health & Well-being API..."
echo ""

# Test root endpoint
echo "1. Testing root endpoint..."
curl -s http://localhost:8000/ | python3 -m json.tool
echo ""

# Test health check
echo "2. Testing health check..."
curl -s http://localhost:8000/health | python3 -m json.tool
echo ""

# Test getting health parameters (should return empty array if no data)
echo "3. Testing GET /api/health-parameters..."
curl -s http://localhost:8000/api/health-parameters | python3 -m json.tool
echo ""

# Test getting journal entries (should return empty array if no data)
echo "4. Testing GET /api/journal-entries..."
curl -s http://localhost:8000/api/journal-entries | python3 -m json.tool
echo ""

echo "✅ API tests complete!"
echo ""
echo "If you see JSON responses, your API is working! 🎉"
