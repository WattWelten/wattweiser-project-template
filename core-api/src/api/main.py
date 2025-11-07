# TEMPLATE: FastAPI Main Application
# Anpassen für dein Projekt:
# - Endpoints hinzufügen
# - Authentication anpassen
# - Models anpassen

from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import os

# FastAPI App erstellen
app = FastAPI(
    title="API Service",  # TEMPLATE: Anpassen
    description="API Service Template",  # TEMPLATE: Anpassen
    version="1.0.0"
)

# CORS Middleware (optional)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TEMPLATE: In Production einschränken
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Authentication (optional)
# TEMPLATE: Anpassen für dein Projekt
APP_TOKEN = os.getenv("APP_TOKEN", "your-token-here")

async def verify_token(authorization: Optional[str] = Header(None)):
    """Token-Verification für geschützte Endpoints"""
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    token = authorization.replace("Bearer ", "")
    if token != APP_TOKEN:
        raise HTTPException(status_code=401, detail="Invalid token")
    return token

# Health Check (öffentlich, keine Auth)
@app.get("/health")
async def health():
    """Health Check Endpoint"""
    return {
        "status": "healthy",
        "service": "api-service"  # TEMPLATE: Anpassen
    }

# Root Endpoint
@app.get("/")
async def root():
    """Root Endpoint"""
    return {
        "message": "API Service",  # TEMPLATE: Anpassen
        "version": "1.0.0"
    }

# Beispiel-Endpoint (mit Authentication)
@app.get("/api/v1/example")
async def example_endpoint(token: str = Depends(verify_token)):
    """Beispiel-Endpoint mit Authentication"""
    return {
        "message": "Example endpoint",
        "data": []
    }

# TEMPLATE: Weitere Endpoints hier hinzufügen

