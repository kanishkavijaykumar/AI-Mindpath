"""
AI-Powered Personalized Learning Platform - FastAPI Backend
Main entry point for the application

Run with: uvicorn main:app --reload
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from database import init_db
from config import APP_NAME, APP_VERSION, ALLOWED_ORIGINS
from routes import (
    users_router,
    quizzes_router,
    learning_paths_router,
    resources_router,
    progress_router,
    skills_router,
)


# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan manager for FastAPI application.
    Handles startup and shutdown events.
    """
    # Startup
    print("🚀 Initializing database...")
    init_db()
    print("✅ Database initialized successfully!")
    print(f"🎓 {APP_NAME} v{APP_VERSION} is running")
    
    yield
    
    # Shutdown
    print("🛑 Shutting down application...")


# Create FastAPI application instance
app = FastAPI(
    title=APP_NAME,
    description="A production-ready backend for AI-powered personalized learning",
    version=APP_VERSION,
    lifespan=lifespan,
)


# Add CORS middleware to handle cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint to verify the API is running.
    
    Returns: Status message
    """
    return {
        "status": "healthy",
        "app": APP_NAME,
        "version": APP_VERSION,
    }


# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint with API information.
    
    Returns: API metadata
    """
    return {
        "app": APP_NAME,
        "version": APP_VERSION,
        "message": "Welcome to the AI-Powered Learning Platform API",
        "docs": "/docs",
        "health": "/health",
    }


# Include all routers
#
# User Management
print("Registering user routes...")
app.include_router(users_router)

# Skill Assessment
print("Registering quiz routes...")
app.include_router(quizzes_router)

# Skill Management
print("Registering skill routes...")
app.include_router(skills_router)

# Learning Paths
print("Registering learning path routes...")
app.include_router(learning_paths_router)

# Resources
print("Registering resource routes...")
app.include_router(resources_router)

# Progress Tracking
print("Registering progress routes...")
app.include_router(progress_router)


# Global exception handler for more informative error responses
@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """
    Global exception handler for unhandled exceptions.
    
    Args:
        request: Request object
        exc: Exception object
        
    Returns: Error response
    """
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "error": str(exc),
        },
    )


if __name__ == "__main__":
    import uvicorn
    
    # Run the application
    print("\n" + "="*60)
    print(f"Starting {APP_NAME} v{APP_VERSION}")
    print("="*60)
    print(f"📚 Visit API documentation: http://localhost:8000/docs")
    print(f"🏥 Health check: http://localhost:8000/health")
    print("="*60 + "\n")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
