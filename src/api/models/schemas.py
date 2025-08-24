"""
Pydantic models for request/response schemas
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    """Request model for financial queries"""
    question: str = Field(..., description="The financial question to ask")
    include_sources: bool = Field(True, description="Whether to include source documents")
    max_results: int = Field(5, description="Maximum number of results to return")


class SourceDocument(BaseModel):
    """Model for source document information"""
    content: str = Field(..., description="Document content")
    source: str = Field(..., description="Source of the document")
    relevance_score: float = Field(..., description="Relevance score")
    metadata: Dict[str, Any] = Field(default_factory=dict)


class QueryResponse(BaseModel):
    """Response model for financial queries"""
    answer: str = Field(..., description="The generated answer")
    sources: Optional[List[SourceDocument]] = Field(None, description="Source documents")
    query_time: float = Field(..., description="Time taken to process the query")
    success: bool = Field(True, description="Whether the query was successful")
