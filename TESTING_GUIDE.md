# Testing Guide - Verify Everything Works

## 🧪 Complete Testing Checklist

Follow these steps to verify your production template works end-to-end.

## Step 1: Verify Backend Dependencies

```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

**Expected:** All packages install successfully

## Step 2: Test Production Backend Locally

```bash
# Make sure you're in the backend directory
cd backend

# Test that main_prod.py imports correctly
python3 -c "from main_prod import app; print('✅ Backend imports successfully!')"
```

**Expected:** No errors, success message

## Step 3: Start Production Backend

```bash
# From project root
./start_production.sh
```

**OR manually:**
```bash
cd backend
source venv/bin/activate
gunicorn main_prod:app -w 2 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

**Expected:** Server starts on http://localhost:8000

## Step 4: Test API Endpoints

Open a **new terminal** and run these tests:

### Test 1: Health Check
```bash
curl http://localhost:8000/health
```

**Expected:**
```json
{"status":"healthy","database":"connected","timestamp":"...","version":"2.0.0"}
```

### Test 2: Root Endpoint
```bash
curl http://localhost:8000/
```

**Expected:**
```json
{"message":"Health & Well-being API","version":"2.0.0","status":"operational",...}
```

### Test 3: Get Health Parameters (should be empty)
```bash
curl http://localhost:8000/api/v1/health-parameters
```

**Expected:**
```json
{"success":true,"data":{"items":[],"count":0,"limit":50,"offset":0}}
```

### Test 4: Create Health Parameter
```bash
curl -X POST http://localhost:8000/api/v1/health-parameters \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2024-01-15",
    "blood_pressure_systolic": 120,
    "blood_pressure_diastolic": 80,
    "heart_rate": 72,
    "weight": 70.5
  }'
```

**Expected:**
```json
{"success":true,"data":{...},"message":"Health parameters saved successfully"}
```

### Test 5: Get Health Parameters (should have data)
```bash
curl http://localhost:8000/api/v1/health-parameters
```

**Expected:** Returns the entry you just created

### Test 6: Create Journal Entry
```bash
curl -X POST http://localhost:8000/api/v1/journal-entries \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2024-01-15",
    "mood": "Good",
    "energy_level": 7,
    "sleep_hours": 8.0,
    "exercise_minutes": 30,
    "stress_level": 3,
    "journal_text": "Had a great day today!",
    "gratitude": "Grateful for good health"
  }'
```

**Expected:** Success response

### Test 7: Get Journal Entries
```bash
curl http://localhost:8000/api/v1/journal-entries
```

**Expected:** Returns the entry you just created

## Step 5: Test Frontend

### Start Frontend (in a new terminal)
```bash
cd frontend
npm start
```

**Expected:** Browser opens to http://localhost:3000

### Test Frontend Features

1. **Health Parameters Tab:**
   - Fill in form fields
   - Click "Save Health Parameters"
   - Should see success message

2. **Journal Entry Tab:**
   - Fill in form fields
   - Click "Save Journal Entry"
   - Should see success message

3. **History Tab:**
   - Click "Refresh"
   - Should see your saved entries

## Step 6: Verify Database

1. Go to your Supabase dashboard
2. Open **Table Editor**
3. Check `health_parameters` table - should see your test data
4. Check `journal_entries` table - should see your test data

## Step 7: Test API Versioning

### Test v1 Endpoints (new)
```bash
curl http://localhost:8000/api/v1/health-parameters
```

### Test Legacy Endpoints (backward compatibility)
```bash
curl http://localhost:8000/api/health-parameters
```

**Expected:** Both should work

## Step 8: Test Error Handling

### Test Invalid Data
```bash
curl -X POST http://localhost:8000/api/v1/health-parameters \
  -H "Content-Type: application/json" \
  -d '{"invalid": "data"}'
```

**Expected:** Error response (but not a crash)

## Step 9: Test Production Build (Frontend)

```bash
cd frontend
npm run build
```

**Expected:** Creates `build/` folder with optimized files

### Test Production Build Locally
```bash
# Install serve if needed
npm install -g serve

# Serve the build
serve -s build -l 3000
```

**Expected:** Production build works in browser

## Step 10: Run Automated Test Script

```bash
# From project root
./test_api.sh
```

**Expected:** All API tests pass

## ✅ Success Criteria

- [ ] Backend starts without errors
- [ ] Health check returns "healthy"
- [ ] Can create health parameters via API
- [ ] Can retrieve health parameters via API
- [ ] Can create journal entries via API
- [ ] Can retrieve journal entries via API
- [ ] Frontend loads and displays correctly
- [ ] Can submit forms from frontend
- [ ] Data appears in Supabase database
- [ ] History view shows saved entries
- [ ] Production build works

## 🐛 Troubleshooting

### Backend won't start
- Check `.env` file exists in `backend/`
- Verify SUPABASE_URL and SUPABASE_KEY are set
- Check virtual environment is activated

### API returns errors
- Check Supabase connection
- Verify database tables exist
- Check RLS policies (should be disabled for testing)

### Frontend can't connect
- Verify backend is running on port 8000
- Check `frontend/.env` has `REACT_APP_API_URL=http://localhost:8000`
- Check browser console for errors

### Database errors
- Verify tables exist in Supabase
- Check RLS is disabled (for testing)
- Verify Supabase credentials are correct

## 🎯 Next: Production Deployment

Once all tests pass:
1. Review `DEPLOYMENT.md`
2. Set up production environment variables
3. Deploy backend
4. Deploy frontend
5. Test production deployment

---

**Ready to test?** Start with Step 1! 🚀
