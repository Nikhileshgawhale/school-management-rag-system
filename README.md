# 🏫 School Management RAG System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.49.1-FF4B4B.svg)](https://streamlit.io/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-1.0.20-green.svg)](https://www.trychroma.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> An AI-powered RAG (Retrieval-Augmented Generation) system for querying school policy documents using natural language. Built with Streamlit, ChromaDB, and Ollama's Gemma 2B model.

**🔗 Repository:** [https://github.com/Nikhileshgawhale/school-management-rag-system](https://github.com/Nikhileshgawhale/school-management-rag-system)

================================================================================

## QUICK START GUIDE

For immediate setup after extracting the ZIP file:

1. EXTRACT the ZIP file to your desired location
2. INSTALL Python 3.11+ from python.org (if not already installed)
3. OPEN terminal/command prompt in the extracted folder
4. RUN the following commands:

Windows:
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python setup_ollama.py
    python query_cli.py "What is Raising Attainment?"

macOS/Linux:
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python setup_ollama.py
    python query_cli.py "What is Raising Attainment?"

================================================================================

## OVERVIEW

The School Management RAG System is a comprehensive AI-powered solution that enables 
natural language querying of school policy documents. Built with state-of-the-art 
technologies, it combines ChromaDB vector storage, Ollama's Gemma 2B model, and 
advanced hybrid search capabilities to provide accurate, contextual answers from 
your school's documentation.

## WHAT'S INCLUDED IN THIS ZIP

This package contains everything you need to run the RAG system:

CORE FILES:
- main.py                 - Main demo script with example queries
- query_cli.py           - Command-line interface for querying
- streamlit_app.py       - Web interface dashboard
- rag_system.py          - Core RAG system orchestrator
- llm_interface.py       - LLM integration (Ollama + Gemma)
- vector_store.py        - Vector database and search engine
- document_processor.py  - PDF processing and chunking
- config.py              - System configuration settings
- setup_ollama.py        - Automated Ollama setup script

CONFIGURATION:
- requirements.txt       - All Python dependencies with versions
- README.md              - This comprehensive guide

SAMPLE DATA:
- data/docs/             - Sample PDF documents for testing
  - attendance_policy.pdf
  - code_of_conduct.pdf  
  - grading_policy.pdf

WEB INTERFACE:
- pages/                 - Streamlit web interface pages
  - Analytics dashboard
  - System settings
  - Document explorer

GENERATED DURING USE:
- cli_queries.json       - Auto-saved query history
- rag_results.json       - Demo script results
- chroma_db/             - Vector database (created automatically)

## KEY FEATURES

ADVANCED SEARCH CAPABILITIES:
- Hybrid Search: Combines semantic embeddings with TF-IDF keyword search
- Smart Reranking: Uses cross-encoder models for improved result relevance
- Multi-modal Retrieval: Supports different search strategies for various query types

INTELLIGENT PROCESSING:
- Recursive Chunking: Optimized 800-character chunks with 100-character overlap
- Context-Aware Responses: Maintains document context for accurate answers
- Source Attribution: Tracks and cites specific document sources

FLEXIBLE OUTPUT OPTIONS:
- Auto-Save Functionality: Automatically saves all queries and responses to JSON
- Multiple Interfaces: CLI, interactive mode, and web-based Streamlit interface
- Structured JSON Output: Standardized response format for easy integration

USER-FRIENDLY INTERFACES:
- Command Line Interface: Quick queries and batch processing
- Interactive Mode: Conversational query experience
- Web Dashboard: Beautiful Streamlit interface with analytics and document management

## SYSTEM ARCHITECTURE

                    ┌─────────────────┐
                    │   PDF Documents │
                    └─────────┬───────┘
                              │
                    ┌─────────▼───────┐
                    │ Document        │
                    │ Processor       │
                    └─────────┬───────┘
                              │
                    ┌─────────▼───────┐
                    │ Recursive Text  │
                    │ Splitter        │
                    │ (800 chars)     │
                    └─────────┬───────┘
                              │
                    ┌─────────▼───────┐
                    │ Document Chunks │
                    └─────┬─────┬─────┘
                          │     │
              ┌───────────▼─┐ ┌─▼───────────┐
              │ Embedding  │ │ TF-IDF      │
              │ Generator  │ │ Vectorizer  │
              │ (MiniLM)   │ │             │
              └───────┬────┘ └────┬────────┘
                      │           │
              ┌───────▼────┐ ┌────▼────────┐
              │ ChromaDB   │ │ TF-IDF      │
              │ Vector     │ │ Index       │
              │ Store      │ │             │
              └───────┬────┘ └────┬────────┘
                      │           │
    ┌─────────────────▼───────────▼─────────────────┐
    │            Hybrid Search Engine               │
    │        (Semantic + Keyword Search)            │
    └─────────────────┬─────────────────────────────┘
                      │
    ┌─────────────────▼─────────────────────────────┐
    │            Cross-Encoder Reranking            │
    │          (Top 20 → Top 5 Results)             │
    └─────────────────┬─────────────────────────────┘
                      │
    ┌─────────────────▼─────────────────────────────┐
    │             Ollama LLM                        │
    │            (Gemma 2B)                         │
    └─────────────────┬─────────────────────────────┘
                      │
    ┌─────────────────▼─────────────────────────────┐
    │          Formatted Response                   │
    │        (JSON + Auto-Save)                     │
    └─────────────────┬─────────────────────────────┘
                      │
    ┌─────────────────▼─────────────────────────────┐
    │          User Interface                       │
    │       (CLI / Web / Interactive)               │
    └───────────────────────────────────────────────┘

COMPONENT BREAKDOWN:

Component               Technology                      Purpose
--------------------------------------------------------------------------------
Document Processor      LangChain PyPDFLoader          Extracts text from PDFs
Text Splitter          Recursive Character Splitter   Creates optimized chunks
Vector Store           ChromaDB + all-MiniLM-L6-v2    Semantic similarity search
Keyword Search         TF-IDF Vectorizer              Traditional keyword matching
Reranking              cross-encoder/ms-marco          Improves result relevance
LLM Engine             Ollama + Gemma 2B              Generates human responses
Interface Layer        Streamlit + CLI                User interaction

## INSTALLATION

PREREQUISITES:
- Python 3.8+ (Python 3.11+ recommended)
- 4GB+ RAM (for running Gemma 2B model)
- 10GB+ Storage (for models and dependencies)
- Internet connection (for downloading Ollama and models)

================================================================================

WINDOWS INSTALLATION:

Step 1: Install Python
    # Download and install Python 3.11+ from python.org
    # During installation, check "Add Python to PATH"
    
    # Verify installation
    python --version

Step 2: Extract and Setup Environment
    # Extract the ZIP file to your desired location
    # Open PowerShell/Command Prompt as Administrator
    # Navigate to the extracted folder
    cd path\to\school-management-rag
    
    # Create virtual environment
    python -m venv .venv
    
    # Activate virtual environment
    .venv\Scripts\activate
    
    # You should see (.venv) in your prompt

Step 3: Install Dependencies
    # Upgrade pip
    python -m pip install --upgrade pip
    
    # Install all dependencies
    pip install -r requirements.txt

Step 4: Install and Setup Ollama
    # Download and install Ollama from https://ollama.ai/download
    # After installation, Ollama will start automatically
    
    # Open a new PowerShell window and pull the Gemma model
    ollama pull gemma:2b
    
    # Verify installation
    ollama list

Step 5: Setup the RAG System
    # Run the setup script
    python setup_ollama.py
    
    # If successful, test the system
    python query_cli.py "What is Raising Attainment?"

================================================================================

macOS INSTALLATION:

Step 1: Install Python
    # Option 1: Install from python.org (Recommended)
    # Download Python 3.11+ from python.org
    
    # Option 2: Use Homebrew (if already installed)
    brew install python@3.11
    
    # Verify installation
    python3 --version

Step 2: Extract and Setup Environment
    # Extract the ZIP file to your desired location
    # Open Terminal
    # Navigate to the extracted folder
    cd path/to/school-management-rag
    
    # Create virtual environment
    python3 -m venv .venv
    
    # Activate virtual environment
    source .venv/bin/activate
    
    # You should see (.venv) in your prompt

Step 3: Install Dependencies
    # Upgrade pip
    python -m pip install --upgrade pip
    
    # Install all dependencies
    pip install -r requirements.txt

Step 4: Install and Setup Ollama
    # Download and install Ollama
    curl -fsSL https://ollama.ai/install.sh | sh
    
    # Start Ollama service
    ollama serve &
    
    # Pull the Gemma model
    ollama pull gemma:2b
    
    # Verify installation
    ollama list

Step 5: Setup the RAG System
    # Run the setup script
    python setup_ollama.py
    
    # If successful, test the system
    python query_cli.py "What is Raising Attainment?"

================================================================================

LINUX INSTALLATION:

Step 1: Install Python
    # Ubuntu/Debian
    sudo apt update
    sudo apt install python3 python3-pip python3-venv
    
    # CentOS/RHEL/Fedora
    sudo dnf install python3 python3-pip
    
    # Verify installation
    python3 --version

Step 2: Extract and Setup Environment
    # Extract the ZIP file to your desired location
    # Open Terminal
    # Navigate to the extracted folder
    cd path/to/school-management-rag
    
    # Create virtual environment
    python3 -m venv .venv
    
    # Activate virtual environment
    source .venv/bin/activate

Step 3: Install Dependencies
    # Upgrade pip
    python -m pip install --upgrade pip
    
    # Install all dependencies
    pip install -r requirements.txt

Step 4: Install and Setup Ollama
    # Download and install Ollama
    curl -fsSL https://ollama.ai/install.sh | sh
    
    # Start Ollama service
    ollama serve &
    
    # Pull the Gemma model
    ollama pull gemma:2b
    
    # Verify installation
    ollama list

Step 5: Setup the RAG System
    # Run the setup script
    python setup_ollama.py
    
    # Test the system
    python query_cli.py "What is Raising Attainment?"

================================================================================

## FIRST-TIME SETUP NOTES

IMPORTANT: After extracting the ZIP file:

1. DO NOT move individual files - keep the folder structure intact
2. Your PDF documents should be placed in data/docs/ directory
3. The first run will take longer as it downloads and sets up models
4. Ensure you have a stable internet connection for initial setup
5. The system creates a chroma_db/ folder for the vector database

TESTING THE INSTALLATION:
After running setup_ollama.py, verify everything works:
    # Test the CLI
    python query_cli.py "What are the school values?"
    
    # Test the web interface  
    streamlit run streamlit_app.py
    # Then open http://localhost:8501 in your browser
    
    # Test the demo script
    python main.py


================================================================================

## USAGE GUIDE

DOCUMENT SETUP:

First, place your PDF documents in the data/docs/ directory:

    data/
      docs/
        attendance_policy.pdf
        grading_policy.pdf
        code_of_conduct.pdf
        ... (your PDF documents)

================================================================================

COMMAND LINE INTERFACE:

The CLI provides the fastest way to query your documents:

Basic Queries:
    # Activate virtual environment first
    # Windows: .venv\Scripts\activate
    # macOS/Linux: source .venv/bin/activate
    
    # Simple query
    python query_cli.py "What is the attendance policy?"
    
    # Query with debug information
    python query_cli.py "How are tardies handled?" --debug
    
    # JSON output only
    python query_cli.py "What is the grading scale?" --json
    
    # Search without LLM processing
    python query_cli.py "dress code" --search-only

Advanced Options:
    # Interactive conversational mode
    python query_cli.py --interactive
    
    # Custom output file
    python query_cli.py "What are the school values?" --output-file my_queries.json
    
    # Disable auto-save
    python query_cli.py "Quick question" --no-save
    
    # Force system rebuild
    python query_cli.py "test query" --rebuild

Auto-Save Feature:
All queries are automatically saved to cli_queries.json with:
- Timestamp
- Question and answer
- Source document
- Query type (full_query or search_only)

================================================================================

WEB INTERFACE (STREAMLIT):

Launch the web dashboard:
    streamlit run streamlit_app.py

Access at: http://localhost:8501

Features:
- Main Chat Interface - Interactive Q&A with persistent chat history
- Analytics Dashboard - Query performance metrics and usage statistics  
- System Settings - Real-time configuration and system management
- Document Explorer - Browse, search, and manage your document collection
- Real-time Visualizations - Processing times, document usage, and query patterns
- Search Method Controls - Choose between semantic, keyword, hybrid, or reranked search
- Export Capabilities - Download chat history, analytics, and query logs

================================================================================

INTERACTIVE MODE:

Perfect for conversational querying:
    python query_cli.py --interactive

Commands in Interactive Mode:
- quit or exit - Exit the program
- debug on/off - Toggle debug information
- json on/off - Toggle JSON output format
- search <query> - Search without LLM processing
- status - Display system status

================================================================================

DEMO SCRIPTS:

Run Example Queries:
    python main.py
    (Processes documents, runs predefined queries, saves results to rag_results.json)

Compare Search Methods:
    python main.py search
    (Demonstrates different search algorithms side-by-side)

Interactive Demo:
    python main.py interactive
    (Launches interactive query session)

================================================================================

## CONFIGURATION

Main Configuration (config.py):

Customize system behavior by editing config.py:

    # Document Processing Settings
    CHUNK_SIZE = 800              # Characters per chunk (larger = more context)
    CHUNK_OVERLAP = 100           # Character overlap between chunks
    DOCS_PATH = Path("data/docs") # Path to PDF documents
    
    # Search Configuration
    HYBRID_SEARCH_ALPHA = 0.5     # 0=keyword only, 1=semantic only
    TOP_K_RESULTS = 20            # Initial search results
    TOP_K_RERANK = 5              # Final results after reranking
    
    # Model Settings
    OLLAMA_MODEL = "gemma:2b"                              # LLM model
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"                  # Embedding model
    RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2" # Reranking model
    
    # Database Settings
    CHROMA_DB_PATH = "./chroma_db"        # Vector database location
    COLLECTION_NAME = "school_documents"  # Collection name

Performance Tuning:

Parameter             Description           Recommended Values
--------------------------------------------------------------------------------
CHUNK_SIZE           Text chunk size       800 (balanced), 1200 (more context), 400 (faster)
TOP_K_RESULTS        Initial search        20 (default), 30 (thorough), 10 (fast)
TOP_K_RERANK         Final results count   5 (default), 3 (focused), 10 (comprehensive)
HYBRID_SEARCH_ALPHA  Search balance        0.5 (balanced), 0.7 (more semantic), 0.3 (more keyword)

================================================================================

## OUTPUT FORMATS

Successful Query Response:
    {
      "id": "12345-abcd-6789-efgh",
      "question": "What is the attendance policy?",
      "answers": "Students must maintain 90% attendance. After 3 unexcused absences, parents will be contacted.",
      "doc_id": "attendance_policy.pdf",
      "timestamp": "2024-01-15T10:30:45.123456",
      "type": "full_query"
    }

Unknown Answer Response:
    {
      "id": "12345-abcd-6789-efgh",
      "question": "What is the school's policy on time travel?",
      "answers": "I don't know.",
      "doc_id": null,
      "timestamp": "2024-01-15T10:30:45.123456",
      "type": "full_query"
    }

Search-Only Response:
    {
      "timestamp": "2024-01-15T10:30:45.123456",
      "query": "dress code",
      "type": "search_only",
      "results_count": 8,
      "results": [
        {
          "content": "Students must wear appropriate business casual attire...",
          "doc_id": "code_of_conduct.pdf",
          "score": 0.8421,
          "metadata": {...}
        }
      ]
    }

================================================================================

## EXAMPLE QUERIES

Academic Policies:
    python query_cli.py "What is the grading scale used by the school?"
    python query_cli.py "How are final grades calculated?"
    python query_cli.py "What are the requirements for graduation?"

Student Conduct:
    python query_cli.py "What is the dress code policy?"
    python query_cli.py "What are the consequences for cheating?"
    python query_cli.py "How are behavioral issues handled?"

Attendance & Scheduling:
    python query_cli.py "After how many unexcused absences will the school contact a guardian?"
    python query_cli.py "How are tardies handled?"
    python query_cli.py "What is the makeup work policy?"

School Operations:
    python query_cli.py "What are the school values?"
    python query_cli.py "What is the homework policy?"
    python query_cli.py "How does the school handle emergencies?"

================================================================================

## PERFORMANCE & OPTIMIZATION

System Performance:
- Processing Speed: ~2-3 seconds per query (including LLM inference)
- Memory Usage: ~2-4GB RAM (depending on model and document size)
- Storage: ~1-2GB for models and embeddings
- Concurrent Users: Supports multiple CLI sessions simultaneously

Optimization Tips:
1. Chunk Size: 800 characters provides optimal balance between context and speed
2. Hybrid Search: Combines semantic understanding with keyword precision
3. Reranking: Ensures top 5 results are most relevant using cross-encoder
4. Local Processing: All data remains on your machine for privacy and speed

================================================================================

## TROUBLESHOOTING

Common Issues:

Ollama Connection Problems:
    # Check if Ollama is running
    ollama list
    
    # Start Ollama service
    # Windows: Ollama starts automatically
    # macOS/Linux: ollama serve
    
    # Test model directly
    ollama run gemma:2b "Hello"

Memory Issues:
    # In config.py, reduce these values:
    TOP_K_RESULTS = 10        # Default: 20
    CHUNK_SIZE = 400          # Default: 800
    TOP_K_RERANK = 3          # Default: 5

PDF Processing Issues:
- Ensure PDFs are text-based (not scanned images)
- For scanned PDFs, consider OCR preprocessing
- Check PDF file permissions and corruption

Virtual Environment Issues:
    # Recreate virtual environment
    rm -rf .venv  # or rmdir /s .venv on Windows
    python -m venv .venv
    source .venv/bin/activate  # or .venv\Scripts\activate on Windows
    pip install -r requirements.txt

System Status Check:
    # Quick system verification
    python -c "from rag_system import SchoolManagementRAG; rag = SchoolManagementRAG(); print('System OK' if rag.initialize_system() else 'System Error')"

================================================================================

## DEPENDENCIES

Core Components:

Package               Purpose                           Version
--------------------------------------------------------------------------------
langchain            Document processing & LLM         0.3.27
chromadb             Vector database                   1.0.20
ollama               Local LLM interface               0.5.3
sentence-transformers Text embeddings & cross-encoder  3.1.0
streamlit            Web interface                     1.49.1

Full Dependencies:
See requirements.txt for complete list with pinned versions ensuring compatibility.

================================================================================

## TECHNICAL SPECIFICATIONS

Architecture: Retrieval-Augmented Generation (RAG)
Programming Language: Python 3.8+
Vector Database: ChromaDB
Language Model: Ollama + Gemma 2B
Embedding Model: all-MiniLM-L6-v2
Reranking Model: cross-encoder/ms-marco-MiniLM-L-6-v2
Document Processing: LangChain + PyPDF
Web Framework: Streamlit
Search Methods: Hybrid (Semantic + TF-IDF)

Performance Characteristics:
- Query Response Time: 2-3 seconds
- Memory Requirements: 2-4GB RAM
- Storage Requirements: 1-2GB
- Supported Document Types: PDF (text-based)
- Concurrent Sessions: Multiple CLI sessions supported

================================================================================ 