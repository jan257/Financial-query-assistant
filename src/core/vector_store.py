"""
FAISS vector store implementation
"""
import os
import pickle
import numpy as np
from typing import List, Dict, Any, Optional
import faiss
from sentence_transformers import SentenceTransformer

from config.settings import settings


class VectorStore:
    """FAISS-based vector store for document embeddings"""
    
    def __init__(self):
        self.embedding_model = None
        self.index = None
        self.documents = []
        self.dimension = 384  # Default for all-MiniLM-L6-v2
        self.index_path = settings.vector_db_path
        
    async def initialize(self):
        """Initialize the vector store"""
        try:
            # Load embedding model
            self.embedding_model = SentenceTransformer(settings.embedding_model)
            self.dimension = self.embedding_model.get_sentence_embedding_dimension()
            
            # Try to load existing index or create new one
            if self._index_exists():
                self._load_index()
                print(f"Loaded existing FAISS index with {self.index.ntotal} documents")
            else:
                self.index = faiss.IndexFlatL2(self.dimension)
                print("Created new FAISS index")
                
        except Exception as e:
            print(f"Failed to initialize vector store: {e}")
            raise
    
    async def add_document(self, content: str, source: str, 
                          metadata: Optional[Dict[str, Any]] = None):
        """Add a document to the vector store"""
        try:
            # Generate embedding
            embedding = self.embedding_model.encode([content])[0]
            
            # Add to FAISS index
            self.index.add(np.array([embedding], dtype=np.float32))
            
            # Store document metadata
            self.documents.append({
                "content": content,
                "source": source,
                "metadata": metadata or {}
            })
            
        except Exception as e:
            print(f"Failed to add document: {e}")
            raise
    
    async def similarity_search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        try:
            if self.index.ntotal == 0:
                return []
            
            # Generate query embedding
            query_embedding = self.embedding_model.encode([query])
            
            # Search in FAISS index
            k = min(k, self.index.ntotal)
            distances, indices = self.index.search(
                np.array([query_embedding], dtype=np.float32), k
            )
            
            # Prepare results
            results = []
            for distance, idx in zip(distances, indices):
                if idx < len(self.documents):
                    doc = self.documents[idx]
                    results.append({
                        "content": doc["content"],
                        "source": doc["source"],
                        "metadata": doc["metadata"],
                        "score": float(1 / (1 + distance))  # Convert to similarity score
                    })
            
            return results
            
        except Exception as e:
            print(f"Failed to search documents: {e}")
            return []
        

    def _index_exists(self) -> bool:
        """
        Checks if the FAISS index and documents metadata exist on disk.
        """
        return (os.path.exists(f"{self.index_path}.faiss") and
                os.path.exists(f"{self.index_path}.pkl"))

