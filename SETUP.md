# Quick Setup Guide

## Step 1: Supabase Setup

1. Go to https://supabase.com and create a new project
2. Once your project is created, go to Settings > API
3. Copy your:
   - Project URL (looks like: `https://xxxxx.supabase.co`)
   - Anon/Public Key (starts with `eyJ...`)

## Step 2: Create Database Tables

1. In your Supabase project, go to the SQL Editor
2. Open the file `backend/supabase_schema.sql`
3. Copy and paste the entire SQL script into the SQL Editor
4. Click "Run" to execute the script
5. Verify the tables were created by checking the Table Editor

## Step 3: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
# Copy the example file and edit it:
cp .env.example .env
# Or create it manually with:
# SUPABASE_URL=your_supabase_url_here
# SUPABASE_KEY=your_supabase_key_here

# Edit .env file with your Supabase credentials
# Use your favorite text editor to add your Supabase URL and Key

# Start the FastAPI server
uvicorn main:app --reload --port 8000
```

The backend should now be running at http://localhost:8000

## Step 4: Frontend Setup

Open a new terminal window:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file
# Copy the example file:
cp .env.example .env
# Or create it manually with:
# REACT_APP_API_URL=http://localhost:8000

# Start the React development server
npm start
```

The frontend should now be running at http://localhost:3000

## Step 5: Test the Application

1. Open your browser and go to http://localhost:3000
2. Try submitting a health parameter entry
3. Try submitting a journal entry
4. Check the History tab to see your entries
5. Verify data in Supabase by going to Table Editor in your Supabase dashboard

## Troubleshooting

### Backend Issues

- **Import errors**: Make sure your virtual environment is activated and all dependencies are installed
- **Supabase connection errors**: Verify your `.env` file has the correct SUPABASE_URL and SUPABASE_KEY
- **Port already in use**: Change the port in the uvicorn command: `--port 8001`

### Frontend Issues

- **API connection errors**: Make sure the backend is running and the REACT_APP_API_URL in `.env` matches your backend URL
- **npm install fails**: Try deleting `node_modules` and `package-lock.json`, then run `npm install` again
- **CORS errors**: Make sure the backend CORS settings in `main.py` include your frontend URL

### Supabase Issues

- **Table not found**: Make sure you ran the SQL schema script in Supabase SQL Editor
- **Permission denied**: Check that Row Level Security policies are set correctly (the schema includes permissive policies for development)

## Next Steps

- Customize the forms to add more health parameters
- Add user authentication for multi-user support
- Add data visualization/charts for health trends
- Add export functionality for health data
