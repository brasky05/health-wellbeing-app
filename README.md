# Health & Well-being Journal Application

A full-stack application for tracking health parameters and well-being journal entries, built with React, FastAPI, and Supabase.

## Project Structure

```
SupaBase_Example/
├── frontend/          # React application
├── backend/           # FastAPI application
├── README.md
└── .env.example      # Environment variables template
```

## Features

- Health parameters tracking (blood pressure, heart rate, weight, etc.)
- Daily well-being journal entries
- Secure data storage with Supabase
- RESTful API with FastAPI
- Modern React UI components

## Setup Instructions

### Prerequisites

- Node.js (v18 or higher)
- Python (v3.9 or higher)
- Supabase account and project

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the backend directory:
```bash
cp .env.example .env
```

5. Update `.env` with your Supabase credentials:
```
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
```

6. Run the FastAPI server:
```bash
uvicorn main:app --reload --port 8000
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env` file in the frontend directory:
```bash
cp .env.example .env
```

4. Update `.env` with your API URL:
```
REACT_APP_API_URL=http://localhost:8000
```

5. Start the development server:
```bash
npm start
```

### Supabase Setup

1. Create a new Supabase project at https://supabase.com
2. Run the SQL script in `backend/supabase_schema.sql` to create the necessary tables
3. Copy your project URL and anon key to the backend `.env` file

## Usage

1. Start the backend server (port 8000)
2. Start the frontend server (port 3000)
3. Navigate to http://localhost:3000
4. Fill out health parameters and journal entries
5. Submit to save data to Supabase
