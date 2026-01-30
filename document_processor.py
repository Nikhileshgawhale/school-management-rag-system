"""
Document processing module for the School Management RAG System
Handles PDF loading and recursive chunking
"""
import os
from pathlib import Path
from typing import List, Dict, Any
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
import config

class DocumentProcessor:
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", ".", "!", "?", ",", " ", ""]
        )
    
    def load_pdf(self, file_path: Path) -> List[Document]:
        """Load a PDF file and return documents"""
        try:
            loader = PyPDFLoader(str(file_path))
            documents = loader.load()
            
            # Add document metadata
            for doc in documents:
                doc.metadata["doc_id"] = file_path.name
                doc.metadata["source"] = str(file_path)
            
            return documents
        except Exception as e:
            print(f"Error loading PDF {file_path}: {str(e)}")
            return []
    
    def chunk_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into chunks using recursive text splitter"""
        try:
            chunks = self.text_splitter.split_documents(documents)
            
            # Add chunk metadata (ensure all values are strings for ChromaDB compatibility)
            for i, chunk in enumerate(chunks):
                # Clean metadata to avoid ChromaDB issues
                clean_metadata = {
                    "doc_id": chunk.metadata.get("doc_id", "unknown"),
                    "source": chunk.metadata.get("source", "unknown"),
                    "chunk_id": str(i),
                    "chunk_size": str(len(chunk.page_content))
                }
                chunk.metadata = clean_metadata
            
            return chunks
        except Exception as e:
            print(f"Error chunking documents: {str(e)}")
            return []
    
    def process_documents(self, docs_path: Path = None) -> List[Document]:
        """Process all PDF documents in the docs directory"""
        if docs_path is None:
            docs_path = config.DOCS_PATH
        
        all_documents = []
        all_chunks = []
        
        # Load all PDF files
        for pdf_file in docs_path.glob("*.pdf"):
            print(f"Processing {pdf_file.name}...")
            documents = self.load_pdf(pdf_file)
            all_documents.extend(documents)
        
        # Chunk all documents
        if all_documents:
            print(f"Chunking {len(all_documents)} documents...")
            all_chunks = self.chunk_documents(all_documents)
            print(f"Created {len(all_chunks)} chunks")
        
        return all_chunks
    
    def get_document_info(self, chunks: List[Document]) -> Dict[str, Any]:
        """Get information about processed documents"""
        doc_info = {}
        
        for chunk in chunks:
            doc_id = chunk.metadata.get("doc_id", "unknown")
            if doc_id not in doc_info:
                doc_info[doc_id] = {
                    "total_chunks": 0,
                    "total_characters": 0
                }
            
            doc_info[doc_id]["total_chunks"] += 1
            doc_info[doc_id]["total_characters"] += len(chunk.page_content)
        
        return doc_info 