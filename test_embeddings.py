"""
Test script to verify all-MiniLM-L6-v2 embeddings are working correctly
"""
import config
from langchain_community.embeddings import SentenceTransformerEmbeddings

def test_embeddings():
    """Test all-MiniLM-L6-v2 embeddings functionality"""
    print("=== Testing all-MiniLM-L6-v2 Embeddings ===\n")
    
    try:
        # Initialize embeddings
        print(f"Loading model: {config.EMBEDDING_MODEL}")
        embeddings = SentenceTransformerEmbeddings(
            model_name=config.EMBEDDING_MODEL
        )
        print("✓ Model loaded successfully")
        
        # Test embedding generation
        test_texts = [
            "This is a test document about school attendance policy.",
            "Students must follow the dress code guidelines.",
            "What are the consequences for academic dishonesty?"
        ]
        
        print(f"\nTesting embeddings for {len(test_texts)} sample texts...")
        
        for i, text in enumerate(test_texts, 1):
            print(f"Test {i}: {text[:50]}...")
            
            # Generate embedding
            embedding = embeddings.embed_query(text)
            
            print(f"  ✓ Embedding generated: {len(embedding)} dimensions")
            print(f"  ✓ Sample values: {embedding[:5]}")
        
        # Test batch embedding
        print(f"\nTesting batch embeddings...")
        batch_embeddings = embeddings.embed_documents(test_texts)
        print(f"✓ Batch embeddings generated: {len(batch_embeddings)} embeddings")
        print(f"✓ Each embedding has {len(batch_embeddings[0])} dimensions")
        
        print(f"\n🎉 all-MiniLM-L6-v2 embeddings are working correctly!")
        print(f"Model: {config.EMBEDDING_MODEL}")
        print(f"Embedding dimensions: {len(embedding)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing embeddings: {str(e)}")
        print(f"\nTroubleshooting tips:")
        print(f"1. Make sure you have installed: pip install sentence-transformers")
        print(f"2. Ensure you have sufficient RAM")
        print(f"3. Check internet connection for model download")
        return False

if __name__ == "__main__":
    test_embeddings() 