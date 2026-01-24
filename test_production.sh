#!/bin/bash

# Production Testing Script
# This script tests the production backend

echo "🧪 Testing Production Backend"
echo "=============================="
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

BASE_URL="http://localhost:8000"

# Test 1: Health Check
echo "Test 1: Health Check"
echo "-------------------"
response=$(curl -s -w "\n%{http_code}" $BASE_URL/health)
http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" == "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} - Health check successful"
    echo "Response: $body" | python3 -m json.tool 2>/dev/null || echo "$body"
else
    echo -e "${RED}❌ FAIL${NC} - Health check failed (HTTP $http_code)"
    echo "Response: $body"
fi
echo ""

# Test 2: Root Endpoint
echo "Test 2: Root Endpoint"
echo "---------------------"
response=$(curl -s -w "\n%{http_code}" $BASE_URL/)
http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" == "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} - Root endpoint works"
else
    echo -e "${RED}❌ FAIL${NC} - Root endpoint failed (HTTP $http_code)"
fi
echo ""

# Test 3: Get Health Parameters (empty)
echo "Test 3: Get Health Parameters (empty)"
echo "--------------------------------------"
response=$(curl -s -w "\n%{http_code}" $BASE_URL/api/v1/health-parameters)
http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" == "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} - Get health parameters works"
    echo "Response: $body" | python3 -m json.tool 2>/dev/null | head -5 || echo "$body" | head -3
else
    echo -e "${RED}❌ FAIL${NC} - Get health parameters failed (HTTP $http_code)"
fi
echo ""

# Test 4: Create Health Parameter
echo "Test 4: Create Health Parameter"
echo "--------------------------------"
response=$(curl -s -w "\n%{http_code}" -X POST $BASE_URL/api/v1/health-parameters \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2024-01-15",
    "blood_pressure_systolic": 120,
    "blood_pressure_diastolic": 80,
    "heart_rate": 72,
    "weight": 70.5
  }')
http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" == "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} - Create health parameter works"
    echo "Response: $body" | python3 -m json.tool 2>/dev/null | head -10 || echo "$body" | head -5
else
    echo -e "${RED}❌ FAIL${NC} - Create health parameter failed (HTTP $http_code)"
    echo "Response: $body"
fi
echo ""

# Test 5: Get Health Parameters (with data)
echo "Test 5: Get Health Parameters (with data)"
echo "-----------------------------------------"
response=$(curl -s -w "\n%{http_code}" $BASE_URL/api/v1/health-parameters)
http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" == "200" ]; then
    count=$(echo "$body" | python3 -c "import sys, json; data=json.load(sys.stdin); print(data.get('data', {}).get('count', 0))" 2>/dev/null || echo "0")
    if [ "$count" -gt "0" ]; then
        echo -e "${GREEN}✅ PASS${NC} - Found $count health parameter(s)"
    else
        echo -e "${YELLOW}⚠️  WARNING${NC} - No data found (might be expected)"
    fi
else
    echo -e "${RED}❌ FAIL${NC} - Get health parameters failed (HTTP $http_code)"
fi
echo ""

# Test 6: Create Journal Entry
echo "Test 6: Create Journal Entry"
echo "-----------------------------"
response=$(curl -s -w "\n%{http_code}" -X POST $BASE_URL/api/v1/journal-entries \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2024-01-15",
    "mood": "Good",
    "energy_level": 7,
    "sleep_hours": 8.0,
    "exercise_minutes": 30,
    "stress_level": 3,
    "journal_text": "Test entry",
    "gratitude": "Testing"
  }')
http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" == "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} - Create journal entry works"
else
    echo -e "${RED}❌ FAIL${NC} - Create journal entry failed (HTTP $http_code)"
    echo "Response: $body"
fi
echo ""

# Summary
echo "=============================="
echo "Testing Complete!"
echo ""
echo "Next steps:"
echo "1. Check Supabase dashboard to verify data was saved"
echo "2. Test frontend by running: cd frontend && npm start"
echo "3. Review TESTING_GUIDE.md for complete testing checklist"
echo ""
