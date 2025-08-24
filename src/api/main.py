"""
FastAPI application for Financial Query Assistant
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from config.settings import settings
from src.api.routes.query import router as query_router, rag_pipeline
from src.core.rag_pipeline import RAGPipeline

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application startup and shutdown"""
    global rag_pipeline
    
    # Startup: Initialize RAG pipeline
    print("Initializing RAG pipeline...")
    try:
        pipeline = RAGPipeline()
        await pipeline.initialize()
        
        # Make pipeline available to routes
        from src.api.routes import query
        query.rag_pipeline = pipeline
        
        print("RAG pipeline initialized successfully!")
    except Exception as e:
        print(f"Failed to initialize: {e}")
        raise
    
    yield
    
    # Shutdown
    print("Shutting down...")

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="An AI-powered financial query assistant using RAG",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(query_router, prefix="/api/v1", tags=["queries"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": f"Welcome to {settings.app_name}",
        "version": settings.app_version,
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
