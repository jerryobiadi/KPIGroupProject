# backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Database imports
from app.database import engine, Base
from app import models

# Routers
from app.routers import auth, users

# Create tables
Base.metadata.create_all(bind=engine)

# ── ONE app instance ─────────────────────────────
app = FastAPI(
    title="Intern & Corps Member KPI Tracker API",
    description="Local development API for directorate intern/corps performance tracking",
    version="0.1.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api", tags=["Users"])

# Root endpoint
@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Intern KPI Tracker API is running",
        "status": "healthy",
        "environment": "local development"
    }

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}