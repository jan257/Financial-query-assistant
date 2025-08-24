"""
FastAPI routes for handling queries
"""
from fastapi import APIRouter, HTTPException, Depends

from src.api.models.schemas import QueryRequest, QueryResponse
from src.core.rag_pipeline import RAGPipeline

router = APIRouter()

# Global RAG pipeline instance (will be injected)
rag_pipeline = None

async def get_rag_pipeline() -> RAGPipeline:
    """Get the RAG pipeline instance"""
    global rag_pipeline
    if not rag_pipeline or not rag_pipeline.initialized:
        raise HTTPException(status_code=503, detail="RAG pipeline not initialized")
    return rag_pipeline

@router.post("/query", response_model=QueryResponse)
async def process_query(
    request: QueryRequest,
    pipeline: RAGPipeline = Depends(get_rag_pipeline)
):
    """Process a financial query"""
    try:
        response = await pipeline.process_query(
            question=request.question,
            include_sources=request.include_sources,
            max_results=request.max_results
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@router.get("/examples")
async def get_example_queries():
    """Get example queries for testing"""
    return {
        "examples": [
            {"question": "What is portfolio diversification?"},
            {"question": "How does Federal Reserve policy affect markets?"},
            {"question": "What are the current interest rates?"}
        ]
    }
