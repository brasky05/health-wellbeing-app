from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="Health & Well-being API", version="1.0.0")

# CORS middleware to allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Supabase client
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")

if not supabase_url or not supabase_key:
    raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in environment variables")

supabase: Client = create_client(supabase_url, supabase_key)

# Pydantic models for request/response
class HealthParameter(BaseModel):
    date: str
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None
    heart_rate: Optional[int] = None
    weight: Optional[float] = None
    temperature: Optional[float] = None
    blood_sugar: Optional[float] = None
    notes: Optional[str] = None

class JournalEntry(BaseModel):
    date: str
    mood: Optional[str] = None
    energy_level: Optional[int] = None  # 1-10 scale
    sleep_hours: Optional[float] = None
    exercise_minutes: Optional[int] = None
    stress_level: Optional[int] = None  # 1-10 scale
    journal_text: Optional[str] = None
    gratitude: Optional[str] = None

class CombinedEntry(BaseModel):
    health_parameters: Optional[HealthParameter] = None
    journal_entry: Optional[JournalEntry] = None

# Health Parameters Endpoints
@app.post("/api/health-parameters", response_model=dict)
async def create_health_parameter(health_param: HealthParameter):
    """Create a new health parameter entry"""
    try:
        data = health_param.dict()
        result = supabase.table("health_parameters").insert(data).execute()
        return {"success": True, "data": result.data[0] if result.data else None}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health-parameters", response_model=dict)
async def get_health_parameters(limit: int = 50, offset: int = 0):
    """Get health parameters with pagination"""
    try:
        result = supabase.table("health_parameters").select("*").order("date", desc=True).limit(limit).offset(offset).execute()
        return {"success": True, "data": result.data, "count": len(result.data)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Journal Entries Endpoints
@app.post("/api/journal-entries", response_model=dict)
async def create_journal_entry(journal_entry: JournalEntry):
    """Create a new journal entry"""
    try:
        data = journal_entry.dict()
        result = supabase.table("journal_entries").insert(data).execute()
        return {"success": True, "data": result.data[0] if result.data else None}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/journal-entries", response_model=dict)
async def get_journal_entries(limit: int = 50, offset: int = 0):
    """Get journal entries with pagination"""
    try:
        result = supabase.table("journal_entries").select("*").order("date", desc=True).limit(limit).offset(offset).execute()
        return {"success": True, "data": result.data, "count": len(result.data)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Combined Entry Endpoint
@app.post("/api/entries", response_model=dict)
async def create_combined_entry(entry: CombinedEntry):
    """Create both health parameters and journal entry in one request"""
    try:
        results = {}
        
        if entry.health_parameters:
            health_data = entry.health_parameters.dict()
            health_result = supabase.table("health_parameters").insert(health_data).execute()
            results["health_parameters"] = health_result.data[0] if health_result.data else None
        
        if entry.journal_entry:
            journal_data = entry.journal_entry.dict()
            journal_result = supabase.table("journal_entries").insert(journal_data).execute()
            results["journal_entry"] = journal_result.data[0] if journal_result.data else None
        
        return {"success": True, "data": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/entries", response_model=dict)
async def get_all_entries(limit: int = 50, offset: int = 0):
    """Get all entries (health parameters and journal entries)"""
    try:
        health_result = supabase.table("health_parameters").select("*").order("date", desc=True).limit(limit).offset(offset).execute()
        journal_result = supabase.table("journal_entries").select("*").order("date", desc=True).limit(limit).offset(offset).execute()
        
        return {
            "success": True,
            "data": {
                "health_parameters": health_result.data,
                "journal_entries": journal_result.data
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Health & Well-being API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
