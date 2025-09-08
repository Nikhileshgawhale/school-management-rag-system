"""
Debug script to test the RAG system step by step
"""
from rag_system import SchoolManagementRAG
import config

def debug_rag_system():
    """Debug the RAG system with detailed output"""
    print("=== RAG System Debug ===\n")
    
    # Initialize the system
    rag = SchoolManagementRAG()
    
    print("1. Initializing system...")
    if not rag.initialize_system():
        print("❌ System initialization failed!")
        return
    
    print("✅ System initialized successfully\n")
    
    # Test query
    test_question = "After how many unexcused absences will the school contact a guardian?"
    print(f"2. Testing query: '{test_question}'\n")
    
    # Check document retrieval
    print("3. Testing document retrieval...")
    search_results = rag.search_documents(test_question, "hybrid_rerank")
    
    if search_results:
        print(f"✅ Found {len(search_results)} relevant documents:")
        for i, result in enumerate(search_results, 1):
            print(f"   {i}. Score: {result['score']:.4f}")
            print(f"      Doc: {result['doc_id']}")
            print(f"      Content: {result['content'][:150]}...\n")
    else:
        print("❌ No documents found!")
        return
    
    # Test different search methods
    print("4. Comparing search methods...")
    search_types = ["semantic", "keyword", "hybrid", "hybrid_rerank"]
    
    for search_type in search_types:
        results = rag.search_documents(test_question, search_type)
        print(f"   {search_type}: {len(results)} results")
    
    print()
    
    # Test the full query
    print("5. Testing full query pipeline...")
    result = rag.query(test_question, "debug_q1")
    
    print(f"Question: {result['question']}")
    print(f"Answer: {result['answers']}")
    print(f"Source: {result['doc_id']}")
    
    # System status
    print("\n6. System status:")
    status = rag.get_system_status()
    print(f"   Documents in vector store: {status['vector_store'].get('document_count', 'Unknown')}")
    print(f"   LLM available: {status['llm_available']}")
    print(f"   Chunk size: {status['config']['chunk_size']}")
    print(f"   Top K results: {status['config']['top_k_results']}")
    print(f"   Rerank to: {status['config']['top_k_rerank']}")

if __name__ == "__main__":
    debug_rag_system() 