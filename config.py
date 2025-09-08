"""
Configuration settings for the School Management RAG System
"""
import os
from pathlib import Path

# Document processing settings
CHUNK_SIZE = 300  # Increased for more meaningful chunks
CHUNK_OVERLAP = 50
DOCS_PATH = Path("data/docs")

# ChromaDB settings
CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "school_documents"

# Ollama settings
OLLAMA_MODEL = "gemma:2b"  # Gemma 2B model
OLLAMA_BASE_URL = "http://localhost:11434"

# Embedding model settings
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Reranking model settings
RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"

# Search settings
HYBRID_SEARCH_ALPHA = 0.5  # Balance between semantic (0) and keyword (1) search
TOP_K_RESULTS = 20
TOP_K_RERANK = 5  # Number of results after reranking

# Output settings
UNKNOWN_ANSWER = "I don't know." 