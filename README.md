# School Management RAG System

A comprehensive Retrieval-Augmented Generation (RAG) system for querying school management documents using ChromaDB, Ollama with Gemma 2B, and LangChain. The system implements hybrid search combining semantic and keyword search capabilities with recursive chunking for optimal document processing.

## Features

- **Hybrid Search with Reranking**: Combines semantic and keyword search, then reranks results using a cross-encoder for improved relevance
- **Recursive Chunking**: Processes documents with 80-character chunks and 10-character overlap
- **Gemma Integration**: Uses Ollama with Gemma 2B parameter model for response generation
- **ChromaDB Vector Store**: Efficient vector storage and similarity search
- **Structured Output**: Returns answers in a standardized JSON format
- **Document Source Tracking**: Identifies which document the answer came from

## System Architecture

```
Input Documents (PDF) 
    ↓
Document Processor (Recursive Chunking)
    ↓
Vector Store (ChromaDB + TF-IDF)
    ↓
Hybrid Search (Semantic + Keyword)
    ↓
Reranking (Cross-Encoder)
    ↓
LLM Processing (Ollama + Gemma)
    ↓
Structured JSON Output
```

## Installation

### Prerequisites

1. **Python 3.8+**
2. **Ollama** - Install from [https://ollama.ai/download](https://ollama.ai/download)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Setup Ollama and Gemma

Run the setup script to install and configure Ollama with Gemma:

```bash
python setup_ollama.py
```

This script will:
- Check if Ollama is installed and running
- Pull the Gemma model if needed
- Test the model connection

### Manual Ollama Setup (if needed)

If the setup script doesn't work, manually install:

```bash
# Start Ollama service
ollama serve

# Pull Gemma model (in another terminal)
ollama pull gemma:2b
```

## Usage

### Basic Demo

Run the main script with example queries:

```bash
python main.py
```

This will:
- Process the PDF documents in `data/docs/`
- Build vector indexes
- Run example queries
- Save results to `rag_results.json`

### Streamlit Web Interface

Launch the web interface:

```bash
streamlit run streamlit_app.py
```

**Features:**
- 🏫 **Main Chat Interface** - Interactive Q&A with chat history
- 📊 **Analytics Dashboard** - Query performance and usage statistics  
- 🔧 **System Settings** - Configuration and system management
- 📚 **Document Explorer** - Browse and search through documents
- 📈 **Real-time Charts** - Processing times and document usage
- 🎛️ **Search Controls** - Choose between different search methods
- 💾 **Export Functionality** - Download chat history and analytics

### Command Line Interface

Query directly from terminal:

```bash
# Single query
python query_cli.py "What is the attendance policy?"

# Interactive mode
python query_cli.py --interactive

# With debug information
python query_cli.py "How are tardies handled?" --debug

# JSON output only
python query_cli.py "What is the grading scale?" --json

# Hide JSON response (human-readable only)
python query_cli.py "What is the grading scale?" --no-json

# Search only (no LLM answer)
python query_cli.py "dress code" --search-only

# Rebuild system first
python query_cli.py "test query" --rebuild
```

### Interactive Mode

For interactive querying:

```bash
python main.py interactive
# OR
python query_cli.py --interactive
```

### Search Comparison

To compare different search modes:

```bash
python main.py search
```

## Configuration

Edit `config.py` to customize:

```python
# Document processing
CHUNK_SIZE = 80
CHUNK_OVERLAP = 10

# Search parameters
HYBRID_SEARCH_ALPHA = 0.5  # 0=keyword only, 1=semantic only
TOP_K_RESULTS = 20
TOP_K_RERANK = 5  # Final results after reranking

# Model settings
OLLAMA_MODEL = "gemma:2b"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
```

## Input Format

Place your PDF documents in:
```
data/
  docs/
    attendance_policy.pdf
    grading_policy.pdf
    code_of_conduct.pdf
```

## Output Format

The system returns structured JSON responses:

```json
{
  "id": "q7",
  "question": "After how many unexcused absences will the school contact a guardian?",
  "answers": "after 3 unexcused absences",
  "doc_id": "attendance_policy.pdf"
}
```

If the answer cannot be found:
```json
{
  "id": "q8",
  "question": "What is the school's policy on aliens?",
  "answers": "I don't know.",
  "doc_id": null
}
```

## System Components

### 1. Document Processor (`document_processor.py`)
- Loads PDF files using LangChain's PyPDFLoader
- Implements recursive chunking with configurable size and overlap
- Adds metadata to track document sources

### 2. Vector Store (`vector_store.py`)
- ChromaDB for semantic vector storage
- TF-IDF for keyword search capabilities
- Hybrid search combining both approaches
- Cross-encoder reranking for improved relevance

### 3. LLM Interface (`llm_interface.py`)
- Ollama integration for local LLM inference
- Prompt engineering for school policy questions
- Response formatting and validation

### 4. RAG System (`rag_system.py`)
- Orchestrates all components
- Manages system initialization and querying
- Handles error cases and fallbacks

## Example Queries

The system can answer questions like:

- "After how many unexcused absences will the school contact a guardian?"
- "What is the grading scale used by the school?"
- "What are the consequences for cheating?"
- "What is the dress code policy?"
- "How are tardies handled?"

## Performance Notes

- **Chunk Size**: 80 characters ensures fine-grained retrieval
- **Hybrid Search + Reranking**: Retrieves 20 candidates, then reranks to top 5 using cross-encoder
- **Gemma Model**: Lightweight but capable 2B parameter model
- **Local Processing**: All data stays on your machine

## Troubleshooting

### Ollama Connection Issues

1. Ensure Ollama is running: `ollama serve`
2. Check if model is available: `ollama list`
3. Test model directly: `ollama run gemma:2b "Hello"`

### Memory Issues

If you encounter memory issues:
1. Reduce `TOP_K_RESULTS` in config
2. Use a smaller chunk size
3. Consider using a smaller model

### PDF Processing Issues

Ensure PDFs are text-based (not scanned images). For scanned PDFs, you'd need OCR preprocessing.

## Dependencies

- `langchain`: Document processing and LLM integration
- `chromadb`: Vector database for semantic search
- `ollama`: Local LLM interface
- `pypdf`: PDF document loading
- `sentence-transformers`: Text embeddings and cross-encoder reranking
- `scikit-learn`: TF-IDF implementation

## License

This project is open source and available under the MIT License. 