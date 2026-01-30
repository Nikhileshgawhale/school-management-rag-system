"""
Main RAG System for School Management Documents
Orchestrates document processing, vector storage, and question answering
"""
import os
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore', category=FutureWarning, module='huggingface_hub')
os.environ['CHROMA_TELEMETRY_DISABLED'] = '1'

import json
import uuid
from typing import Dict, Any, List, Optional
from document_processor import DocumentProcessor
from vector_store import HybridVectorStore
from llm_interface import OllamaInterface
import config

class SchoolManagementRAG:
    def __init__(self):
        self.document_processor = DocumentProcessor()
        self.vector_store = HybridVectorStore()
        self.llm = OllamaInterface()
        self.is_initialized = False
    
    def initialize_system(self, force_rebuild: bool = False) -> bool:
        """Initialize the RAG system by processing documents and building indexes"""
        try:
            print("Initializing School Management RAG System...")
            
            # Clear existing data if force rebuild
            if force_rebuild:
                print("Force rebuild requested - clearing existing data...")
                self.vector_store.clear_collection()
            
            # Check if system is already initialized
            collection_info = self.vector_store.get_collection_info()
            if collection_info.get("status") == "initialized" and collection_info.get("document_count", 0) > 0:
                print(f"System already initialized with {collection_info['document_count']} documents")
                self.is_initialized = True
                return True
            
            # Process documents
            print("Processing documents...")
            chunks = self.document_processor.process_documents()
            
            if not chunks:
                print("No documents found to process!")
                return False
            
            # Add documents to vector store
            print("Building vector store and indexes...")
            self.vector_store.add_documents(chunks)
            
            # Test LLM connection
            print("Testing LLM connection...")
            if not self.llm.test_connection():
                print("Warning: LLM connection test failed. Make sure Ollama is running.")
                print(f"Expected model: {config.OLLAMA_MODEL}")
                print(f"Ollama URL: {config.OLLAMA_BASE_URL}")
            
            # Display system info
            self._display_system_info(chunks)
            
            self.is_initialized = True
            print("RAG system initialized successfully!")
            return True
            
        except Exception as e:
            print(f"Error initializing RAG system: {str(e)}")
            return False
    
    def query(self, question: str, query_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a query and return an answer in the specified format
        """
        if not self.is_initialized:
            return {
                "id": query_id or str(uuid.uuid4()),
                "question": question,
                "answers": "System not initialized. Please run initialize_system() first.",
                "doc_id": None
            }
        
        try:
            print(f"Processing query: {question}")
            
            # Retrieve relevant documents using hybrid search with reranking
            relevant_docs = self.vector_store.hybrid_search_with_rerank(
                query=question,
                k=config.TOP_K_RESULTS,
                alpha=config.HYBRID_SEARCH_ALPHA,
                rerank_top_k=config.TOP_K_RERANK
            )
            
            # Extract just the documents (without scores) for LLM
            context_docs = [doc for doc, score in relevant_docs]
            
            print(f"Retrieved and reranked to {len(context_docs)} most relevant documents")
            
            # Debug: Show retrieved content
            if context_docs:
                print("Sample retrieved content:")
                for i, doc in enumerate(context_docs[:2], 1):
                    content_preview = doc.page_content[:100].replace('\n', ' ')
                    doc_id = doc.metadata.get('doc_id', 'unknown')
                    print(f"  {i}. [{doc_id}] {content_preview}...")
            else:
                print("⚠️  No relevant documents found!")
            
            # Generate answer using LLM
            answer_data = self.llm.generate_answer(question, context_docs)
            
            # Add query ID to response
            answer_data["id"] = query_id or str(uuid.uuid4())
            
            return answer_data
            
        except Exception as e:
            print(f"Error processing query: {str(e)}")
            return {
                "id": query_id or str(uuid.uuid4()),
                "question": question,
                "answers": config.UNKNOWN_ANSWER,
                "doc_id": None
            }
    
    def batch_query(self, questions: List[str]) -> List[Dict[str, Any]]:
        """Process multiple queries and return results"""
        results = []
        for i, question in enumerate(questions):
            query_id = f"q{i+1}"
            result = self.query(question, query_id)
            results.append(result)
        return results
    
    def search_documents(self, query: str, search_type: str = "hybrid_rerank") -> List[Dict[str, Any]]:
        """
        Search documents and return detailed results for debugging/analysis
        """
        if not self.is_initialized:
            return []
        
        try:
            if search_type == "semantic":
                results = self.vector_store.semantic_search(query, k=config.TOP_K_RESULTS)
            elif search_type == "keyword":
                results = self.vector_store.keyword_search(query, k=config.TOP_K_RESULTS)
            elif search_type == "hybrid":
                results = self.vector_store.hybrid_search(
                    query, k=config.TOP_K_RESULTS, alpha=config.HYBRID_SEARCH_ALPHA
                )
            else:  # hybrid_rerank (default)
                results = self.vector_store.hybrid_search_with_rerank(
                    query, k=config.TOP_K_RESULTS, alpha=config.HYBRID_SEARCH_ALPHA, 
                    rerank_top_k=config.TOP_K_RERANK
                )
            
            formatted_results = []
            for doc, score in results:
                formatted_results.append({
                    "content": doc.page_content,
                    "doc_id": doc.metadata.get("doc_id", "unknown"),
                    "score": float(score),
                    "metadata": doc.metadata
                })
            
            return formatted_results
            
        except Exception as e:
            print(f"Error searching documents: {str(e)}")
            return []
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status and statistics"""
        collection_info = self.vector_store.get_collection_info()
        
        status = {
            "initialized": self.is_initialized,
            "vector_store": collection_info,
            "llm_available": self.llm.test_connection(),
            "config": {
                "chunk_size": config.CHUNK_SIZE,
                "chunk_overlap": config.CHUNK_OVERLAP,
                "model": config.OLLAMA_MODEL,
                "embedding_model": config.EMBEDDING_MODEL,
                "rerank_model": config.RERANK_MODEL,
                "hybrid_alpha": config.HYBRID_SEARCH_ALPHA,
                "top_k_results": config.TOP_K_RESULTS,
                "top_k_rerank": config.TOP_K_RERANK
            }
        }
        
        return status
    
    def _display_system_info(self, chunks):
        """Display information about the processed documents"""
        doc_info = self.document_processor.get_document_info(chunks)
        
        print("\n=== System Information ===")
        print(f"Total chunks created: {len(chunks)}")
        print(f"Chunk size: {config.CHUNK_SIZE} characters")
        print(f"Chunk overlap: {config.CHUNK_OVERLAP} characters")
        
        print("\n=== Document Statistics ===")
        for doc_id, info in doc_info.items():
            print(f"{doc_id}: {info['total_chunks']} chunks, {info['total_characters']} characters")
        
        print(f"\nVector store: {config.COLLECTION_NAME}")
        print(f"Embedding model: {config.EMBEDDING_MODEL}")
        print(f"LLM model: {config.OLLAMA_MODEL}")
        print("="*50) 