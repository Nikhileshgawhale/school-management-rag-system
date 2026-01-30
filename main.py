"""
Main script to demonstrate the School Management RAG System
"""
import json
from rag_system import SchoolManagementRAG

def main():
    """Main function to demonstrate the RAG system"""
    # Initialize the RAG system
    rag = SchoolManagementRAG()
    
    print("=== School Management RAG System ===\n")
    
    # Initialize the system
    if not rag.initialize_system():
        print("Failed to initialize the RAG system. Exiting.")
        return
    
    # Example queries based on school management policies
    example_questions =  [
    "What is the legal threshold of unauthorised absences that may trigger a penalty notice under the Attendance Policy?",
    "Who is responsible for leading strategy and reviewing the impact of attendance each term in the Attendance Policy?",
    "What are the six school values that guide pupil behaviour in the Code of Conduct?",
    "What are the expectations for pupils regarding mobile phones and personal devices in the Code of Conduct?",
    "Name three banned items listed in the Code of Conduct and explain the consequence of possession.",
    "What four broad bands are used to assess KS3 pupils against age-related expectations in the Grading Policy?",
    "How many whole-school Data Collection Points (DCPs) are scheduled per year in the Grading Policy, and what is their purpose?",
    "What is the turnaround time for significant assessments to be returned to pupils under the Grading Policy?",
    "What is the role of the SENDCo in the assessment process according to the Grading Policy?",
    "How does the Attendance Policy address pupils with special educational needs or disabilities (SEND) who may require part-time timetables?"
]
    
    print("\n=== Running Example Queries ===\n")
    
    # Process example queries
    results = []
    for i, question in enumerate(example_questions, 1):
        print(f"Query {i}: {question}")
        result = rag.query(question, f"q{i}")
        results.append(result)
        
        # Display result
        print(f"Answer: {result['answers']}")
        print(f"Source: {result['doc_id']}")
        print("-" * 80)
    
    # Save results to JSON file
    output_file = "rag_results.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\nResults saved to {output_file}")
    
    # Display system status
    print("\n=== System Status ===")
    status = rag.get_system_status()
    print(json.dumps(status, indent=2))

def interactive_mode():
    """Interactive mode for testing queries"""
    rag = SchoolManagementRAG()
    
    print("=== Interactive School Management RAG System ===\n")
    
    # Initialize the system
    if not rag.initialize_system():
        print("Failed to initialize the RAG system. Exiting.")
        return
    
    print("System initialized successfully!")
    print("Type your questions about school policies. Type 'quit' to exit.\n")
    
    query_count = 1
    while True:
        try:
            question = input(f"Question {query_count}: ").strip()
            
            if question.lower() in ['quit', 'exit', 'q']:
                break
            
            if not question:
                continue
            
            # Process the query
            result = rag.query(question, f"interactive_{query_count}")
            
            # Display result
            print(f"Answer: {result['answers']}")
            print(f"Source: {result['doc_id']}")
            print("-" * 50)
            
            query_count += 1
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error processing query: {str(e)}")

def search_demo():
    """Demonstrate different search modes"""
    rag = SchoolManagementRAG()
    
    print("=== Search Modes Demonstration ===\n")
    
    # Initialize the system
    if not rag.initialize_system():
        print("Failed to initialize the RAG system. Exiting.")
        return
    
    test_query = "attendance policy"
    search_types = ["semantic", "keyword", "hybrid", "hybrid_rerank"]
    
    for search_type in search_types:
        print(f"\n--- {search_type.upper()} SEARCH ---")
        results = rag.search_documents(test_query, search_type)
        
        for i, result in enumerate(results[:3], 1):  # Show top 3 results
            print(f"{i}. Score: {result['score']:.4f}")
            print(f"   Document: {result['doc_id']}")
            print(f"   Content: {result['content'][:100]}...")
            print()

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode == "interactive":
            interactive_mode()
        elif mode == "search":
            search_demo()
        else:
            print("Usage: python main.py [interactive|search]")
            print("Running default demo mode...")
            main()
    else:
        main() 