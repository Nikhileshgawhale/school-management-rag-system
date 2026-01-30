"""
Vector store management using ChromaDB with hybrid search capabilities
"""
import os
import warnings
import shutil

# Suppress warnings and disable telemetry
warnings.filterwarnings('ignore', category=FutureWarning, module='huggingface_hub')
os.environ['CHROMA_TELEMETRY_DISABLED'] = '1'

from typing import List, Dict, Any, Optional, Tuple
from langchain.schema import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from sentence_transformers import CrossEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import config

class HybridVectorStore:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=config.EMBEDDING_MODEL
        )
        self.reranker = CrossEncoder(config.RERANK_MODEL)
        self.vector_store = None
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        self.documents = []
        
    def initialize_vector_store(self, persist_directory: str = None):
        """Initialize ChromaDB vector store"""
        if persist_directory is None:
            persist_directory = config.CHROMA_DB_PATH
        
        self.vector_store = Chroma(
            collection_name=config.COLLECTION_NAME,
            embedding_function=self.embeddings,
            persist_directory=persist_directory
        )
    
    def add_documents(self, documents: List[Document]):
        """Add documents to both vector store and TF-IDF index"""
        if not self.vector_store:
            self.initialize_vector_store()
        
        # Clean documents to ensure ChromaDB compatibility
        clean_documents = []
        for doc in documents:
            # Create a new document with only essential metadata
            clean_doc = Document(
                page_content=doc.page_content,
                metadata={
                    "doc_id": str(doc.metadata.get("doc_id", "unknown")),
                    "source": str(doc.metadata.get("source", "unknown")),
                    "chunk_id": str(doc.metadata.get("chunk_id", "0")),
                    "chunk_size": str(doc.metadata.get("chunk_size", "0"))
                }
            )
            clean_documents.append(clean_doc)
        
        # Add to ChromaDB
        self.vector_store.add_documents(clean_documents)
        
        # Store documents for TF-IDF
        self.documents = clean_documents
        
        # Build TF-IDF index
        self._build_tfidf_index()
        
        print(f"Added {len(clean_documents)} documents to vector store")
    
    def _build_tfidf_index(self):
        """Build TF-IDF index for keyword search"""
        texts = [doc.page_content for doc in self.documents]
        
        self.tfidf_vectorizer = TfidfVectorizer(
            stop_words='english',
            max_features=5000,
            ngram_range=(1, 2)
        )
        
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(texts)
        print("TF-IDF index built successfully")
    
    def semantic_search(self, query: str, k: int = 5) -> List[Tuple[Document, float]]:
        """Perform semantic search using embeddings"""
        if not self.vector_store:
            return []
        
        results = self.vector_store.similarity_search_with_score(query, k=k)
        return results
    
    def keyword_search(self, query: str, k: int = 5) -> List[Tuple[Document, float]]:
        """Perform keyword search using TF-IDF"""
        if not self.tfidf_vectorizer or not self.tfidf_matrix.size:
            return []
        
        # Transform query
        query_vector = self.tfidf_vectorizer.transform([query])
        
        # Calculate cosine similarity
        similarities = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        
        # Get top k results
        top_indices = np.argsort(similarities)[::-1][:k]
        
        results = []
        for idx in top_indices:
            if similarities[idx] > 0:  # Only include non-zero similarities
                results.append((self.documents[idx], float(similarities[idx])))
        
        return results
    
    def hybrid_search(self, query: str, k: int = 5, alpha: float = 0.5) -> List[Tuple[Document, float]]:
        """
        Perform hybrid search combining semantic and keyword search
        alpha: weight for semantic search (1-alpha for keyword search)
        """
        # Get semantic search results
        semantic_results = self.semantic_search(query, k=k*2)
        
        # Get keyword search results
        keyword_results = self.keyword_search(query, k=k*2)
        
        # Combine and normalize scores
        combined_scores = {}
        
        # Process semantic results
        for doc, score in semantic_results:
            doc_key = (doc.page_content, doc.metadata.get("doc_id", ""))
            # Convert distance to similarity (ChromaDB returns distance, lower is better)
            semantic_sim = 1 / (1 + score)
            combined_scores[doc_key] = {
                "document": doc,
                "semantic_score": semantic_sim,
                "keyword_score": 0.0
            }
        
        # Process keyword results
        for doc, score in keyword_results:
            doc_key = (doc.page_content, doc.metadata.get("doc_id", ""))
            if doc_key in combined_scores:
                combined_scores[doc_key]["keyword_score"] = score
            else:
                combined_scores[doc_key] = {
                    "document": doc,
                    "semantic_score": 0.0,
                    "keyword_score": score
                }
        
        # Calculate hybrid scores
        final_results = []
        for doc_key, scores in combined_scores.items():
            hybrid_score = (alpha * scores["semantic_score"] + 
                          (1 - alpha) * scores["keyword_score"])
            final_results.append((scores["document"], hybrid_score))
        
        # Sort by hybrid score and return top k
        final_results.sort(key=lambda x: x[1], reverse=True)
        return final_results[:k]
    
    def rerank_results(self, query: str, results: List[Tuple[Document, float]], top_k: int = None) -> List[Tuple[Document, float]]:
        """
        Rerank results using a cross-encoder model for better relevance
        """
        if not results:
            return results
        
        if top_k is None:
            top_k = config.TOP_K_RERANK
        
        try:
            # Prepare query-document pairs for reranking
            query_doc_pairs = []
            documents = []
            
            for doc, score in results:
                query_doc_pairs.append([query, doc.page_content])
                documents.append(doc)
            
            # Get reranking scores
            rerank_scores = self.reranker.predict(query_doc_pairs)
            
            # Combine documents with rerank scores
            reranked_results = []
            for i, (doc, original_score) in enumerate(results):
                rerank_score = float(rerank_scores[i])
                reranked_results.append((doc, rerank_score))
            
            # Sort by rerank score and return top k
            reranked_results.sort(key=lambda x: x[1], reverse=True)
            return reranked_results[:top_k]
            
        except Exception as e:
            print(f"Error during reranking: {str(e)}")
            # Fallback to original results if reranking fails
            return results[:top_k]
    
    def hybrid_search_with_rerank(self, query: str, k: int = 20, alpha: float = 0.5, rerank_top_k: int = None) -> List[Tuple[Document, float]]:
        """
        Perform hybrid search followed by reranking for improved relevance
        """
        # First, get more results than needed for reranking
        initial_results = self.hybrid_search(query, k=k, alpha=alpha)
        
        # Then rerank to get the most relevant results
        if rerank_top_k is None:
            rerank_top_k = config.TOP_K_RERANK
        
        reranked_results = self.rerank_results(query, initial_results, rerank_top_k)
        
        return reranked_results
    
    def get_collection_info(self) -> Dict[str, Any]:
        """Get information about the vector store collection"""
        if not self.vector_store:
            return {"status": "not_initialized"}
        
        try:
            collection = self.vector_store._collection
            count = collection.count()
            return {
                "status": "initialized",
                "document_count": count,
                "collection_name": config.COLLECTION_NAME
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def clear_collection(self):
        """Clear the vector store collection"""
        if os.path.exists(config.CHROMA_DB_PATH):
            shutil.rmtree(config.CHROMA_DB_PATH)
            print("Vector store cleared")
        
        self.vector_store = None
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        self.documents = [] 