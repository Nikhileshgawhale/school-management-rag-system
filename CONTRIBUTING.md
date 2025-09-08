# Contributing to School Management RAG System

Thank you for your interest in contributing to the School Management RAG System! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- Ollama (for local LLM inference)

### Setting up the Development Environment

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd school-management-rag
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Ollama:**
   ```bash
   python setup_ollama.py
   ```

5. **Test the installation:**
   ```bash
   python test_embeddings.py
   python debug_rag.py
   ```

## 🛠️ Development Guidelines

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and modular

### Project Structure
```
school-management-rag/
├── config.py              # System configuration
├── document_processor.py  # PDF processing and chunking
├── vector_store.py        # ChromaDB and search implementation
├── llm_interface.py       # Ollama/LLM integration
├── rag_system.py          # Main orchestration
├── query_cli.py           # Command-line interface
├── main.py                # Demo scripts
├── debug_rag.py           # Debugging utilities
├── test_embeddings.py     # Testing utilities
├── data/docs/             # Input documents
└── README.md              # Documentation
```

### Making Changes

1. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes:**
   - Write clean, well-documented code
   - Add tests for new functionality
   - Update documentation as needed

3. **Test your changes:**
   ```bash
   python test_embeddings.py
   python debug_rag.py
   python query_cli.py "test query" --debug
   ```

4. **Commit your changes:**
   ```bash
   git add .
   git commit -m "feat: description of your changes"
   ```

## 🎯 Types of Contributions

### 🐛 Bug Reports
- Use the issue tracker to report bugs
- Include steps to reproduce the issue
- Provide system information (OS, Python version, etc.)
- Include error messages and logs

### 💡 Feature Requests
- Describe the feature and its use case
- Explain how it would benefit users
- Consider implementation complexity

### 🔧 Code Contributions
- **Document Processing**: Improve PDF parsing, add new file formats
- **Search & Retrieval**: Enhance search algorithms, add new embedding models
- **LLM Integration**: Add support for new models, improve prompting
- **CLI Interface**: Add new commands, improve user experience
- **Testing**: Add unit tests, integration tests, performance tests
- **Documentation**: Improve README, add tutorials, create examples

### 📚 Documentation
- Fix typos and improve clarity
- Add examples and tutorials
- Translate documentation
- Create video guides

## 🧪 Testing

### Running Tests
```bash
# Test embeddings
python test_embeddings.py

# Test full system
python debug_rag.py

# Test CLI
python query_cli.py "test query" --debug
```

### Adding Tests
- Add unit tests for new functions
- Test edge cases and error conditions
- Include integration tests for new features

## 📝 Commit Message Guidelines

Use conventional commit format:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting, etc.)
- `refactor:` Code refactoring
- `test:` Adding or updating tests
- `chore:` Maintenance tasks

Examples:
```
feat: add support for DOCX files
fix: resolve memory leak in vector store
docs: update installation instructions
refactor: simplify document chunking logic
```

## 🤝 Pull Request Process

1. **Fork the repository** and create your feature branch
2. **Make your changes** following the development guidelines
3. **Test thoroughly** and ensure all existing tests pass
4. **Update documentation** as needed
5. **Submit a pull request** with:
   - Clear description of changes
   - Reference to any related issues
   - Screenshots/examples if applicable

### Pull Request Review
- Maintainers will review your PR
- Address any feedback or requested changes
- Once approved, your changes will be merged

## 🚨 Security

If you discover security vulnerabilities, please report them privately to the maintainers rather than creating public issues.

## 📞 Getting Help

- **Documentation**: Check the README and inline documentation
- **Issues**: Search existing issues or create a new one
- **Discussions**: Use GitHub Discussions for questions and ideas

## 📜 Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Focus on what's best for the community

## 🎉 Recognition

Contributors will be acknowledged in:
- CHANGELOG.md for significant contributions
- README.md contributors section
- GitHub contributors page

Thank you for contributing to the School Management RAG System! 🙏 