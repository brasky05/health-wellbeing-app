"""
Production-ready FastAPI application
Mobile & Desktop compatible
"""
from fastapi import FastAPI, HTTPException, Request, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional
import os
import logging
from datetime import datetime
from dotenv import load_dotenv
from supabase import create_client, Client
from jose import JWTError, jwt

# Import configuration
try:
    from config import settings
except ImportError:
    # Fallback if config.py doesn't exist
    load_dotenv()
    class Settings:
        ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
        DEBUG = os.getenv("DEBUG", "False").lower() == "true"
        SUPABASE_URL = os.getenv("SUPABASE_URL", "")
        SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")
        SUPABASE_JWT_SECRET = os.getenv("SUPABASE_JWT_SECRET", "")
        CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",") if os.getenv("CORS_ORIGINS") else ["http://localhost:3000"]
        API_V1_PREFIX = "/api/v1"
        LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
        LOG_FILE = os.getenv("LOG_FILE", "app.log")
    settings = Settings()

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
    ]
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Health & Well-being API",
    version="2.0.0",
    description="Production API for Health & Well-being Journal - Mobile & Desktop compatible",
    docs_url="/docs" if settings.ENVIRONMENT == "development" else None,
    redoc_url="/redoc" if settings.ENVIRONMENT == "development" else None,
    openapi_url="/openapi.json" if settings.ENVIRONMENT == "development" else None,
)

# CORS Configuration - Mobile & Desktop compatible
# Mobile apps typically don't need CORS, but web does
cors_origins = settings.CORS_ORIGINS if hasattr(settings, 'CORS_ORIGINS') else [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Initialize Supabase client
if not settings.SUPABASE_URL or not settings.SUPABASE_KEY:
    raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set")

supabase: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)

# Security
security = HTTPBearer(auto_error=False)

# Authentication dependency (optional for now, can be enabled per endpoint)
async def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security)
) -> Optional[dict]:
    """
    Verify JWT token from request
    Returns user info if token is valid, None if no token provided
    For production, make this required on protected endpoints
    """
    if not credentials:
        return None
    
    token = credentials.credentials
    try:
        # Verify JWT token with Supabase
        # In production, use SUPABASE_JWT_SECRET for verification
        if hasattr(settings, 'SUPABASE_JWT_SECRET') and settings.SUPABASE_JWT_SECRET:
            payload = jwt.decode(
                token,
                settings.SUPABASE_JWT_SECRET,
                algorithms=["HS256"],
                options={"verify_signature": True}
            )
            return payload
        else:
            # For development, you might want to skip verification
            # In production, always verify
            logger.warning("JWT verification skipped - SUPABASE_JWT_SECRET not set")
            return {"sub": "anonymous"}  # Placeholder
    except JWTError as e:
        logger.warning(f"JWT verification failed: {e}")
        return None

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Handle all unhandled exceptions"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "Internal server error",
            "detail": str(exc) if settings.DEBUG else "An error occurred"
        }
    )

# Pydantic models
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
    energy_level: Optional[int] = None
    sleep_hours: Optional[float] = None
    exercise_minutes: Optional[int] = None
    stress_level: Optional[int] = None
    journal_text: Optional[str] = None
    gratitude: Optional[str] = None

class CombinedEntry(BaseModel):
    health_parameters: Optional[HealthParameter] = None
    journal_entry: Optional[JournalEntry] = None

class APIResponse(BaseModel):
    success: bool
    data: Optional[dict] = None
    error: Optional[str] = None
    message: Optional[str] = None

# Root endpoints
@app.get("/")
async def root():
    """Root endpoint - API information"""
    return {
        "message": "Health & Well-being API",
        "version": "2.0.0",
        "status": "operational",
        "environment": settings.ENVIRONMENT,
        "docs": "/docs" if settings.ENVIRONMENT == "development" else "disabled"
    }

@app.get("/health")
async def health_check():
    """Enhanced health check with database connectivity"""
    try:
        # Test database connection
        supabase.table("health_parameters").select("id").limit(1).execute()
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.now().isoformat(),
            "version": "2.0.0"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(
            status_code=503,
            detail=f"Service unhealthy: {str(e)}"
        )

# API v1 endpoints (mobile & desktop compatible)
@app.post("/api/v1/health-parameters", response_model=APIResponse)
async def create_health_parameter(
    health_param: HealthParameter,
    user: Optional[dict] = Depends(get_current_user)
):
    """Create a new health parameter entry"""
    try:
        data = health_param.dict()
        # Add user_id if authenticated
        if user and "sub" in user:
            data["user_id"] = user["sub"]
        
        result = supabase.table("health_parameters").insert(data).execute()
        return APIResponse(
            success=True,
            data=result.data[0] if result.data else None,
            message="Health parameters saved successfully"
        )
    except Exception as e:
        logger.error(f"Error creating health parameter: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/health-parameters", response_model=APIResponse)
async def get_health_parameters(
    limit: int = 50,
    offset: int = 0,
    user: Optional[dict] = Depends(get_current_user)
):
    """Get health parameters with pagination"""
    try:
        query = supabase.table("health_parameters").select("*")
        
        # Filter by user if authenticated
        if user and "sub" in user:
            query = query.eq("user_id", user["sub"])
        
        result = query.order("date", desc=True).limit(limit).offset(offset).execute()
        return APIResponse(
            success=True,
            data={"items": result.data, "count": len(result.data), "limit": limit, "offset": offset}
        )
    except Exception as e:
        logger.error(f"Error fetching health parameters: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/journal-entries", response_model=APIResponse)
async def create_journal_entry(
    journal_entry: JournalEntry,
    user: Optional[dict] = Depends(get_current_user)
):
    """Create a new journal entry"""
    try:
        data = journal_entry.dict()
        # Add user_id if authenticated
        if user and "sub" in user:
            data["user_id"] = user["sub"]
        
        result = supabase.table("journal_entries").insert(data).execute()
        return APIResponse(
            success=True,
            data=result.data[0] if result.data else None,
            message="Journal entry saved successfully"
        )
    except Exception as e:
        logger.error(f"Error creating journal entry: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/journal-entries", response_model=APIResponse)
async def get_journal_entries(
    limit: int = 50,
    offset: int = 0,
    user: Optional[dict] = Depends(get_current_user)
):
    """Get journal entries with pagination"""
    try:
        query = supabase.table("journal_entries").select("*")
        
        # Filter by user if authenticated
        if user and "sub" in user:
            query = query.eq("user_id", user["sub"])
        
        result = query.order("date", desc=True).limit(limit).offset(offset).execute()
        return APIResponse(
            success=True,
            data={"items": result.data, "count": len(result.data), "limit": limit, "offset": offset}
        )
    except Exception as e:
        logger.error(f"Error fetching journal entries: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/entries", response_model=APIResponse)
async def create_combined_entry(
    entry: CombinedEntry,
    user: Optional[dict] = Depends(get_current_user)
):
    """Create both health parameters and journal entry in one request"""
    try:
        results = {}
        user_id = user.get("sub") if user and "sub" in user else None
        
        if entry.health_parameters:
            health_data = entry.health_parameters.dict()
            if user_id:
                health_data["user_id"] = user_id
            health_result = supabase.table("health_parameters").insert(health_data).execute()
            results["health_parameters"] = health_result.data[0] if health_result.data else None
        
        if entry.journal_entry:
            journal_data = entry.journal_entry.dict()
            if user_id:
                journal_data["user_id"] = user_id
            journal_result = supabase.table("journal_entries").insert(journal_data).execute()
            results["journal_entry"] = journal_result.data[0] if journal_result.data else None
        
        return APIResponse(
            success=True,
            data=results,
            message="Entries saved successfully"
        )
    except Exception as e:
        logger.error(f"Error creating combined entry: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Backward compatibility - keep old endpoints working
@app.post("/api/health-parameters", response_model=dict)
async def create_health_parameter_legacy(health_param: HealthParameter):
    """Legacy endpoint - use /api/v1/health-parameters"""
    result = await create_health_parameter(health_param, None)
    # Return old format for backward compatibility
    return {"success": result.success, "data": result.data}

@app.get("/api/health-parameters", response_model=dict)
async def get_health_parameters_legacy(limit: int = 50, offset: int = 0):
    """Legacy endpoint - use /api/v1/health-parameters"""
    result = await get_health_parameters(limit, offset, None)
    # Return old format: data should be array directly, not wrapped in items
    if result.data and "items" in result.data:
        return {"success": result.success, "data": result.data["items"], "count": result.data.get("count", 0)}
    return {"success": result.success, "data": result.data or [], "count": 0}

@app.post("/api/journal-entries", response_model=dict)
async def create_journal_entry_legacy(journal_entry: JournalEntry):
    """Legacy endpoint - use /api/v1/journal-entries"""
    result = await create_journal_entry(journal_entry, None)
    # Return old format for backward compatibility
    return {"success": result.success, "data": result.data}

@app.get("/api/journal-entries", response_model=dict)
async def get_journal_entries_legacy(limit: int = 50, offset: int = 0):
    """Legacy endpoint - use /api/v1/journal-entries"""
    result = await get_journal_entries(limit, offset, None)
    # Return old format: data should be array directly, not wrapped in items
    if result.data and "items" in result.data:
        return {"success": result.success, "data": result.data["items"], "count": result.data.get("count", 0)}
    return {"success": result.success, "data": result.data or [], "count": 0}

# Startup event
@app.on_event("startup")
async def startup_event():
    """Run on application startup"""
    logger.info(f"Starting Health & Well-being API - Environment: {settings.ENVIRONMENT}")
    logger.info(f"Supabase URL: {settings.SUPABASE_URL[:30]}...")
    logger.info("API ready to accept requests")

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown"""
    logger.info("Shutting down Health & Well-being API")
