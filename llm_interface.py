"""
LLM interface for Ollama DeepSeek model integration
"""
import json
from typing import Dict, Any, List, Optional
from langchain_community.llms import Ollama
from langchain.schema import Document
import config

class OllamaLLM:
    def __init__(self):
        self.llm = Ollama(
            model=config.OLLAMA_MODEL,
            base_url=config.OLLAMA_BASE_URL,
            temperature=0.1  # Low temperature for more factual responses
        )
    
    def generate_answer(self, question: str, context_docs: List[Document]) -> Dict[str, Any]:
        """
        Generate an answer based on the question and context documents
        Returns the answer in the specified format
        """
        # Prepare context from retrieved documents
        context_text = self._prepare_context(context_docs)
        
        # Create prompt
        prompt = self._create_prompt(question, context_text)
        
        try:
            # Generate response
            response = self.llm.invoke(prompt)
            
            # Parse and format response
            return self._format_response(question, response, context_docs)
            
        except Exception as e:
            print(f"Error generating answer: {str(e)}")
            return {
                "question": question,
                "answers": config.UNKNOWN_ANSWER,
                "doc_id": None
            }
    
    def _prepare_context(self, docs: List[Document]) -> str:
        """Prepare context text from retrieved documents"""
        if not docs:
            return ""
        
        context_parts = []
        for i, doc in enumerate(docs):
            doc_id = doc.metadata.get("doc_id", "unknown")
            content = doc.page_content.strip()
            
            context_parts.append(f"Document: {doc_id}\nContent: {content}")
        
        return "\n\n".join(context_parts)
    
    def _create_prompt(self, question: str, context: str) -> str:
        """Create a prompt for the LLM"""
        if not context.strip():
            return f"""
Question: {question}

Context: No relevant documents found.

Instructions: Since no relevant context is available, respond with "I don't know."

Answer:"""
        
        prompt = f"""
You are a helpful assistant that answers questions about school management policies based on provided documents.

Context from school documents:
{context}

Question: {question}

Instructions:
1. Answer the question based on the information provided in the context above
2. Be specific and provide helpful details
3. If you find relevant information, provide a clear and complete answer
4. Only respond with "I don't know" if the context contains absolutely no relevant information
5. Use your understanding to interpret the context and provide useful answers
6. Quote or reference specific parts of the documents when possible

Answer:"""
        
        return prompt
    
    def _format_response(self, question: str, response: str, context_docs: List[Document]) -> Dict[str, Any]:
        """Format the response according to the specified output format"""
        # Clean up the response
        answer = response.strip()
        
        # Check if the model indicated it doesn't know
        if (("don't know" in answer.lower() and len(answer) < 50) or 
            ("cannot" in answer.lower() and "find" in answer.lower()) or 
            ("no information" in answer.lower()) or
            (len(answer) < 10)):
            return {
                "question": question,
                "answers": config.UNKNOWN_ANSWER,
                "doc_id": None
            }
        
        # Find the most relevant document for this answer
        doc_id = self._identify_source_document(answer, context_docs)
        
        return {
            "question": question,
            "answers": answer,
            "doc_id": doc_id
        }
    
    def _identify_source_document(self, answer: str, context_docs: List[Document]) -> Optional[str]:
        """Identify which document the answer likely came from"""
        if not context_docs:
            return None
        
        # For now, return the document ID of the first (most relevant) document
        # In a more sophisticated implementation, we could analyze which document
        # contains the most relevant information for the specific answer
        return context_docs[0].metadata.get("doc_id")
    
    def test_connection(self) -> bool:
        """Test if Ollama is accessible and the model is available"""
        try:
            response = self.llm.invoke("Hello")
            return True
        except Exception as e:
            print(f"Ollama connection test failed: {str(e)}")
            return False 