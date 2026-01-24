# Quick Start Guide

## ✅ What's Already Done

1. ✅ Backend dependencies installed
2. ✅ Frontend dependencies installed
3. ✅ Project structure created
4. ✅ All code files in place

## 🔧 What You Need to Do Now

### Step 1: Set Up Supabase (5 minutes)

1. **Create a Supabase Project:**
   - Go to https://supabase.com
   - Sign up or log in
   - Click "New Project"
   - Fill in your project details and wait for it to be created

2. **Get Your Supabase Credentials:**
   - In your Supabase project, go to **Settings** → **API**
   - Copy your **Project URL** (looks like: `https://xxxxx.supabase.co`)
   - Copy your **anon/public key** (starts with `eyJ...`)

3. **Create Database Tables:**
   - In Supabase, go to **SQL Editor**
   - Click **New Query**
   - Open the file `backend/supabase_schema.sql` from this project
   - Copy and paste the entire SQL script into the SQL Editor
   - Click **Run** (or press Cmd+Enter)
   - You should see "Success. No rows returned"
   - Verify tables were created: Go to **Table Editor** - you should see `health_parameters` and `journal_entries`

### Step 2: Configure Backend Environment

1. **Create `.env` file in the `backend` directory:**
```bash
cd backend
```

2. **Create the file with your Supabase credentials:**
```bash
cat > .env << EOF
SUPABASE_URL=your_supabase_project_url_here
SUPABASE_KEY=your_supabase_anon_key_here
EOF
```

   Or manually create `backend/.env` with:
```
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Step 3: Configure Frontend Environment

1. **Create `.env` file in the `frontend` directory:**
```bash
cd ../frontend
```

2. **Create the file:**
```bash
cat > .env << EOF
REACT_APP_API_URL=http://localhost:8000
EOF
```

   Or manually create `frontend/.env` with:
```
REACT_APP_API_URL=http://localhost:8000
```

### Step 4: Start the Application

**Terminal 1 - Start Backend:**
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

**Terminal 2 - Start Frontend:**
```bash
cd frontend
npm start
```

The browser should automatically open to http://localhost:3000

## 🎉 You're Ready!

1. Fill out health parameters
2. Write journal entries
3. View your history
4. Check Supabase Table Editor to see your data!

## 🐛 Troubleshooting

**Backend won't start:**
- Make sure `.env` file exists in `backend/` directory
- Check that SUPABASE_URL and SUPABASE_KEY are correct
- Verify virtual environment is activated: `source venv/bin/activate`

**Frontend can't connect to backend:**
- Make sure backend is running on port 8000
- Check `frontend/.env` has `REACT_APP_API_URL=http://localhost:8000`
- Restart frontend after creating/editing `.env` file

**Database errors:**
- Make sure you ran the SQL schema script in Supabase
- Check that tables exist in Supabase Table Editor
- Verify your Supabase credentials are correct
