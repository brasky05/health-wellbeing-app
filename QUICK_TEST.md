# Quick Test Guide - Get Everything Running

## 🚀 Fast Track Testing (5 Minutes)

### Step 1: Start Backend (Terminal 1)

```bash
cd backend
source venv/bin/activate
uvicorn main_prod:app --reload --port 8000
```

**Wait for:** `INFO:     Uvicorn running on http://127.0.0.1:8000`

### Step 2: Test Backend (Terminal 2)

```bash
# Quick health check
curl http://localhost:8000/health

# Run full test suite
./test_production.sh
```

**Expected:** All tests pass ✅

### Step 3: Start Frontend (Terminal 3)

```bash
cd frontend
npm start
```

**Expected:** Browser opens to http://localhost:3000

### Step 4: Test Frontend

1. **Health Parameters Tab:**
   - Fill in: Date, Blood Pressure (120/80), Heart Rate (72)
   - Click "Save Health Parameters"
   - ✅ Should see success message

2. **Journal Entry Tab:**
   - Fill in: Date, Mood (Good), Energy Level (7)
   - Click "Save Journal Entry"
   - ✅ Should see success message

3. **History Tab:**
   - Click "Refresh"
   - ✅ Should see your saved entries

### Step 5: Verify in Supabase

1. Go to https://supabase.com/dashboard
2. Open your project
3. Go to **Table Editor**
4. Check `health_parameters` table
5. Check `journal_entries` table
6. ✅ Should see your test data

## ✅ Success Checklist

- [ ] Backend starts without errors
- [ ] Health check returns "healthy"
- [ ] Can create health parameters
- [ ] Can create journal entries
- [ ] Frontend loads correctly
- [ ] Forms submit successfully
- [ ] Data appears in Supabase

## 🐛 Quick Fixes

**Backend won't start?**
- Check `.env` file exists in `backend/`
- Verify SUPABASE_URL and SUPABASE_KEY are set

**Frontend can't connect?**
- Check backend is running on port 8000
- Verify `frontend/.env` has `REACT_APP_API_URL=http://localhost:8000`

**No data in Supabase?**
- Check RLS is disabled (for testing)
- Verify tables exist
- Check Supabase credentials

## 📚 Full Testing Guide

For comprehensive testing, see `TESTING_GUIDE.md`

---

**Ready?** Start with Step 1! 🎯
