"""
Configuration settings for the Financial Query Assistant
"""
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # API Keys
    perplexity_api_key: str
    openai_api_key: Optional[str] = None
    
    # Application settings
    app_name: str = "Financial Query Assistant"
    app_version: str = "1.0.0"
    debug: bool = True
    host: str = "localhost"
    port: int = 8000
    
    # Database settings
    vector_db_path: str = "./data/embeddings/faiss_index"
    documents_path: str = "./data/documents"
    
    # Model settings
    embedding_model: str = "all-MiniLM-L6-v2"
    max_chunk_size: int = 1000
    chunk_overlap: int = 200
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()
