"""
Main RAG pipeline implementation
"""
import time
from typing import List, Dict, Any

from config.settings import settings
from src.core.vector_store import VectorStore
from src.services.perplexity_client import PerplexityClient
from src.api.models.schemas import QueryResponse, SourceDocument


class RAGPipeline:
    """Main RAG pipeline for processing financial queries"""
    
    def __init__(self):
        self.vector_store = None
        self.perplexity_client = None
        self.initialized = False
    
    async def initialize(self):
        """Initialize all pipeline components"""
        try:
            # Initialize vector store
            self.vector_store = VectorStore()
            await self.vector_store.initialize()
            
            # Initialize Perplexity client
            self.perplexity_client = PerplexityClient()
            
            # Load sample financial documents
            await self._load_sample_documents()
            
            self.initialized = True
            print("RAG pipeline initialized successfully!")
            
        except Exception as e:
            print(f"Failed to initialize RAG pipeline: {e}")
            raise
    
    async def process_query(self, question: str, include_sources: bool = True, 
                          max_results: int = 5) -> QueryResponse:
        """Process a financial query and return response"""
        start_time = time.time()
        
        try:
            # Step 1: Get real-time data if needed
            real_time_context = ""
            if self._needs_real_time_data(question):
                real_time_context = await self.perplexity_client.get_financial_data(question)
            
            # Step 2: Retrieve relevant documents
            retrieved_docs = await self.vector_store.similarity_search(
                query=question, k=max_results
            )
            
            # Step 3: Generate response
            answer = await self._generate_response(
                question=question,
                retrieved_docs=retrieved_docs,
                real_time_context=real_time_context
            )
            
            # Step 4: Prepare sources
            sources = None
            if include_sources:
                sources = [
                    SourceDocument(
                        content=doc["content"],
                        source=doc["source"],
                        relevance_score=doc["score"],
                        metadata=doc["metadata"]
                    )
                    for doc in retrieved_docs
                ]
            
            query_time = time.time() - start_time
            
            return QueryResponse(
                answer=answer,
                sources=sources,
                query_time=query_time,
                success=True
            )
            
        except Exception as e:
            query_time = time.time() - start_time
            return QueryResponse(
                answer=f"I encountered an error: {str(e)}",
                sources=None,
                query_time=query_time,
                success=False
            )
    
    def _needs_real_time_data(self, question: str) -> bool:
        """Check if query needs real-time data"""
        keywords = ["current", "today", "now", "latest", "price", "market"]
        return any(keyword in question.lower() for keyword in keywords)
    
    async def _generate_response(self, question: str, retrieved_docs: List[Dict], real_time_context: str) -> str:
        # Combine retrieved documents as context text
        doc_context = "\n\n".join([doc["content"] for doc in retrieved_docs])
        
        # Construct a prompt including real-time context (if any), historical retrieved chunks, and question
        prompt_parts = []
        if real_time_context:
            prompt_parts.append(f"Real-time financial data:\n{real_time_context}")
        if doc_context:
            prompt_parts.append(f"Relevant financial documents:\n{doc_context}")
        
        prompt_parts.append(f"User question:\n{question}")
        
        full_prompt = "\n\n".join(prompt_parts)
        
        # Send a prompt to Perplexity API, which acts as your LLM here
        llm_response = await self.perplexity_client.get_financial_data(full_prompt)
        
        if llm_response:
            return llm_response
        else:
            # Fallback message
            return "I could not generate an answer based on the retrieved information."

    
    async def _load_sample_documents(self):
        """Load sample financial documents"""
        sample_docs = [
            {
                "content": "Portfolio diversification is the practice of spreading investments across various assets to reduce risk. By not putting all eggs in one basket, investors can minimize the impact of poor performance in any single investment.",
                "source": "investment_basics.txt",
                "metadata": {"topic": "diversification"}
            },
            {
                "content": "The Federal Reserve uses monetary policy tools including interest rates to influence economic activity. When the Fed raises rates, borrowing becomes more expensive, typically slowing economic growth.",
                "source": "monetary_policy.txt",
                "metadata": {"topic": "fed_policy"}
            }
        ]
        
        for doc in sample_docs:
            await self.vector_store.add_document(
                content=doc["content"],
                source=doc["source"],
                metadata=doc["metadata"]
            )
