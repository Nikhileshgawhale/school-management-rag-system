"""
Script to force rebuild the RAG system with updated configuration
"""
from rag_system import SchoolManagementRAG

def rebuild_system():
    """Force rebuild the entire system"""
    print("=== Force Rebuilding RAG System ===\n")
    
    rag = SchoolManagementRAG()
    
    print("Rebuilding system with new configuration...")
    print("This will:")
    print("- Clear existing vector store")
    print("- Reprocess all documents with new chunk size")
    print("- Rebuild all indexes")
    
    if rag.initialize_system(force_rebuild=True):
        print("\n✅ System rebuilt successfully!")
        
        # Test with a sample query
        test_query = "What happens after 3 unexcused absences?"
        print(f"\nTesting with: '{test_query}'")
        result = rag.query(test_query)
        print(f"Answer: {result['answers']}")
        print(f"Source: {result['doc_id']}")
        
    else:
        print("\n❌ System rebuild failed!")

if __name__ == "__main__":
    rebuild_system() 