"""
Command-line interface for the School Management RAG System
"""
import sys
import argparse
import json
from rag_system import SchoolManagementRAG

def main():
    """Main CLI function"""
    parser = argparse.ArgumentParser(description='Query the School Management RAG System')
    parser.add_argument('query', nargs='*', help='Query to ask the system')
    parser.add_argument('--interactive', '-i', action='store_true', help='Run in interactive mode')
    parser.add_argument('--rebuild', '-r', action='store_true', help='Force rebuild the system first')
    parser.add_argument('--debug', '-d', action='store_true', help='Show debug information')
    parser.add_argument('--json', '-j', action='store_true', help='Output in JSON format only')
    parser.add_argument('--no-json', action='store_true', help='Hide JSON response (show only human-readable format)')
    parser.add_argument('--search-only', '-s', action='store_true', help='Only show search results, no LLM answer')
    
    args = parser.parse_args()
    
    # Initialize RAG system
    rag = SchoolManagementRAG()
    
    print("=== School Management RAG System ===")
    
    # Rebuild if requested
    if args.rebuild:
        print("\nRebuilding system...")
        if not rag.initialize_system(force_rebuild=True):
            print("❌ Failed to rebuild system!")
            return 1
        print("✅ System rebuilt successfully!")
    else:
        # Normal initialization
        if not rag.initialize_system():
            print("❌ Failed to initialize system!")
            return 1
    
    # Interactive mode
    if args.interactive:
        run_interactive_mode(rag, args.debug, args.json)
        return 0
    
    # Single query mode
    if args.query:
        query = ' '.join(args.query)
        return run_single_query(rag, query, args.debug, args.json, args.search_only, args.no_json)
    
    # No query provided
    print("\nUsage examples:")
    print("  python query_cli.py 'What is the attendance policy?'")
    print("  python query_cli.py --interactive")
    print("  python query_cli.py --help")
    return 1

def run_single_query(rag, query, debug=False, json_output=False, search_only=False, no_json=False):
    """Run a single query"""
    if debug:
        print(f"\n🔍 Processing: {query}")
    
    if search_only:
        # Only show search results
        results = rag.search_documents(query, "hybrid_rerank")
        
        if json_output:
            print(json.dumps(results, indent=2))
        else:
            print(f"\n📄 Found {len(results)} relevant documents:")
            for i, result in enumerate(results, 1):
                print(f"\n{i}. Score: {result['score']:.4f}")
                print(f"   Document: {result['doc_id']}")
                print(f"   Content: {result['content'][:200]}...")
        return 0
    
    # Full query with LLM
    result = rag.query(query)
    
    if json_output:
        print(json.dumps(result, indent=2))
    else:
        print(f"\n❓ Question: {result['question']}")
        print(f"✅ Answer: {result['answers']}")
        print(f"📄 Source: {result['doc_id']}")
        
        # Show JSON response unless explicitly disabled
        if not no_json:
            print(f"\n📄 JSON Response:")
            print(json.dumps(result, indent=2))
        
        if debug:
            # Show search results too
            search_results = rag.search_documents(query, "hybrid_rerank")
            print(f"\n🔍 Debug - Found {len(search_results)} documents:")
            for i, sr in enumerate(search_results[:3], 1):
                print(f"  {i}. [{sr['doc_id']}] Score: {sr['score']:.4f}")
    
    return 0

def run_interactive_mode(rag, debug=False, json_output=False):
    """Run in interactive mode"""
    print("\n🤖 Interactive mode - Type your questions (or 'quit' to exit)")
    print("Commands:")
    print("  'quit' or 'exit' - Exit the program")
    print("  'debug on/off' - Toggle debug mode")
    print("  'json on/off' - Toggle JSON output")
    print("  'search <query>' - Show only search results")
    print("  'status' - Show system status")
    print()
    
    query_count = 1
    
    while True:
        try:
            user_input = input(f"[{query_count}] Query: ").strip()
            
            # Handle special commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            if user_input.lower().startswith('debug'):
                if 'on' in user_input.lower():
                    debug = True
                    print("🔍 Debug mode enabled")
                elif 'off' in user_input.lower():
                    debug = False
                    print("🔍 Debug mode disabled")
                else:
                    print(f"🔍 Debug mode: {'on' if debug else 'off'}")
                continue
            
            if user_input.lower().startswith('json'):
                if 'on' in user_input.lower():
                    json_output = True
                    print("📄 JSON output enabled")
                elif 'off' in user_input.lower():
                    json_output = False
                    print("📄 JSON output disabled")
                else:
                    print(f"📄 JSON output: {'on' if json_output else 'off'}")
                continue
            
            if user_input.lower().startswith('search '):
                query = user_input[7:]  # Remove 'search ' prefix
                run_single_query(rag, query, debug, json_output, search_only=True, no_json=False)
                continue
            
            if user_input.lower() == 'status':
                status = rag.get_system_status()
                if json_output:
                    print(json.dumps(status, indent=2))
                else:
                    print(f"📊 System Status:")
                    print(f"   Initialized: {status['initialized']}")
                    print(f"   Documents: {status['vector_store'].get('document_count', 'Unknown')}")
                    print(f"   LLM Available: {status['llm_available']}")
                    print(f"   Model: {status['config']['model']}")
                continue
            
            if not user_input:
                continue
            
            # Process the query
            run_single_query(rag, user_input, debug, json_output, search_only=False, no_json=False)
            query_count += 1
            print("-" * 80)  # Separator between queries
            
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted - Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    sys.exit(main()) 