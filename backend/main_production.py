"""
Production-ready FastAPI configuration
This file shows production enhancements you should add to main.py
"""

from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional
import os
import logging
from dotenv import load_dotenv
from supabase import create_client, Client
from jose import JWTError, jwt

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        # Add file handler for production
        # logging.FileHandler('app.log')
    ]
)
logger = logging.getLogger(__name__)

load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Health & Well-being API",
    version="1.0.0",
    docs_url="/docs" if os.getenv("ENVIRONMENT") == "development" else None,  # Disable docs in production
    redoc_url="/redoc" if os.getenv("ENVIRONMENT") == "development" else None
)

# Production CORS configuration
# TODO: Replace with your actual production domain
PRODUCTION_ORIGINS = [
    "https://yourdomain.com",
    "https://www.yourdomain.com",
]

DEVELOPMENT_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=PRODUCTION_ORIGINS if os.getenv("ENVIRONMENT") == "production" else DEVELOPMENT_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Supabase configuration
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
supabase_jwt_secret = os.getenv("SUPABASE_JWT_SECRET")  # For JWT verification

if not supabase_url or not supabase_key:
    raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set")

supabase: Client = create_client(supabase_url, supabase_key)

# Security
security = HTTPBearer()

# Authentication dependency (example - implement based on your auth strategy)
async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Verify JWT token from request
    In production, implement proper token validation
    """
    token = credentials.credentials
    try:
        # Verify JWT token with Supabase
        # This is a placeholder - implement actual verification
        payload = jwt.decode(token, supabase_jwt_secret, algorithms=["HS256"])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

# Enhanced health check
@app.get("/health")
async def health_check():
    """Enhanced health check with database connectivity test"""
    try:
        # Test database connection
        supabase.table("health_parameters").select("id").limit(1).execute()
        return {
            "status": "healthy",
            "database": "connected",
            "version": "1.0.0"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=503, detail=f"Service unhealthy: {str(e)}")

# Example: Protected endpoint (requires authentication)
# @app.get("/api/protected")
# async def protected_route(user: dict = Depends(verify_token)):
#     return {"message": "This is a protected route", "user_id": user.get("sub")}

# Your existing endpoints would go here...
# For now, this is just a template showing production patterns
