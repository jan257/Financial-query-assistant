#!/usr/bin/env python3
"""
Main entry point for the Financial Query Assistant
"""
import uvicorn
from config.settings import settings

if __name__ == "__main__":
    print(f"Starting {settings.app_name} v{settings.app_version}")
    print(f"Server will run at http://{settings.host}:{settings.port}")
    
    uvicorn.run(
        "src.api.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level="info"
    )
