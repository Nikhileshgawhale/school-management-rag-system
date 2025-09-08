# Changelog

All notable changes to the School Management RAG System will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-XX

### Added
- Initial release of School Management RAG System
- ChromaDB vector storage with hybrid search capabilities
- Ollama integration with Gemma 2B model
- Cross-encoder reranking for improved relevance
- Command-line interface with multiple query modes
- Interactive query mode
- Document processing with recursive chunking (300 char chunks, 50 char overlap)
- Support for PDF document ingestion
- Structured JSON output format
- Debug and troubleshooting tools
- Comprehensive documentation and setup scripts

### Features
- **Hybrid Search**: Combines semantic embeddings (all-MiniLM-L6-v2) with TF-IDF keyword search
- **Reranking**: Uses cross-encoder model for final result ranking (TOP_K: 20 → 5)
- **CLI Interface**: Multiple modes including single query, interactive, and search-only
- **Local Processing**: All data remains on user's machine
- **Flexible Configuration**: Easy to modify chunk sizes, models, and search parameters

### Components
- `config.py` - System configuration
- `document_processor.py` - PDF loading and chunking
- `vector_store.py` - ChromaDB and hybrid search implementation
- `llm_interface.py` - Ollama/Gemma integration
- `rag_system.py` - Main orchestration system
- `query_cli.py` - Command-line interface
- `main.py` - Demo and testing scripts
- `debug_rag.py` - Debugging utilities
- `rebuild_system.py` - System rebuild tools
- `test_embeddings.py` - Embedding verification

### Documentation
- Comprehensive README with installation and usage instructions
- Example queries and troubleshooting guides
- API documentation and system architecture overview 