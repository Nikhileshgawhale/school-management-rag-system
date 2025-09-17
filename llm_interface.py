"""
LLM interface for Ollama DeepSeek model integration
"""
import json
from typing import Dict, Any, List, Optional
from langchain_ollama import OllamaLLM
from langchain.schema import Document
import config

class OllamaInterface:
    def __init__(self):
        self.llm = OllamaLLM(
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
            
            # Clean up excessive whitespace and line breaks to make text more readable for LLM
            import re
            content = re.sub(r'\s+', ' ', content)  # Replace multiple whitespace with single space
            content = content.replace(' . ', '. ').replace(' , ', ', ')  # Fix punctuation spacing
            
            context_parts.append(f"Document: {doc_id}\nContent: {content}")
        
        return "\n\n".join(context_parts)
    
    def _create_prompt(self, question: str, context: str) -> str:
        """Create a prompt for the LLM"""
        if not context.strip():
            return f"""
Question: {question}

Context: No relevant documents found.

Instructions: Since no relevant context is available, respond with EXACTLY "I don't know." (nothing else)

Answer:"""
        
        prompt = f"""
You are a helpful assistant that answers questions about school management policies based on provided documents.

Context from school documents:
{context}

Question: {question}

Instructions:
1. Answer the question based ONLY on the information provided in the context above
2. If you find relevant information in the context, provide a DIRECT and CONCISE answer
3. If the context contains absolutely no relevant information to answer the question, respond with EXACTLY "I don't know." (nothing else)
4. Do not make up information or use knowledge outside of the provided context
5. Do NOT include phrases like "Sure, here's the answer" or "The answer is" - just give the direct answer
6. Do NOT use bullet points or formatting - provide a simple, direct response
7. Be as brief as possible while still being complete and accurate

Answer:"""
        
        return prompt
    
    def _format_response(self, question: str, response: str, context_docs: List[Document]) -> Dict[str, Any]:
        """Format the response according to the specified output format"""
        # Clean up the response
        answer = response.strip()
        
        # Remove common conversational prefixes and formatting
        answer = self._clean_response(answer)
        
        # Check if the model indicated it doesn't know - be more strict
        unknown_indicators = [
            "don't know",
            "do not know", 
            "cannot find",
            "unable to find",
            "no information",
            "not mentioned",
            "not found",
            "cannot answer",
            "unable to answer",
            "not available",
            "no relevant",
            "cannot determine"
        ]
        
        # Check for any unknown indicators or very short responses
        if (any(indicator in answer.lower() for indicator in unknown_indicators) or 
            len(answer) < 10 or
            not context_docs):
            return {
                "question": question,
                "answers": config.UNKNOWN_ANSWER,
                "doc_id": None
            }
        
        # Additional check: if the answer seems to indicate uncertainty, force "I don't know."
        uncertainty_phrases = [
            "i'm not sure",
            "it's unclear",
            "seems like",
            "appears to",
            "might be",
            "possibly",
            "based on my knowledge"  # This indicates the model is using external knowledge
        ]
        
        if any(phrase in answer.lower() for phrase in uncertainty_phrases):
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
    
    def _clean_response(self, answer: str) -> str:
        """Clean up the response to make it more concise and direct"""
        # Remove common conversational prefixes
        prefixes_to_remove = [
            "sure, here's the answer to your question:",
            "here's the answer:",
            "the answer is:",
            "based on the context:",
            "according to the documents:",
            "the answer to your question is:",
            "here is the answer:",
            "sure, here's the answer:",
            "the six school values that guide pupil behavior in the code of conduct are:",
            "the answer:"
        ]
        
        answer_lower = answer.lower()
        for prefix in prefixes_to_remove:
            if answer_lower.startswith(prefix):
                answer = answer[len(prefix):].strip()
                break
        
        # Remove bullet points and convert to comma-separated list
        lines = answer.split('\n')
        cleaned_lines = []
        
        for line in lines:
            line = line.strip()
            if line:
                # Remove bullet points
                if line.startswith('•') or line.startswith('-') or line.startswith('*'):
                    line = line[1:].strip()
                elif line.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')):
                    # Remove numbered list formatting
                    line = line.split('.', 1)[1].strip() if '.' in line else line
                
                if line:
                    cleaned_lines.append(line)
        
        # Join multiple items with commas
        if len(cleaned_lines) > 1:
            # Check if this looks like a list of items
            if all(len(line.split()) <= 5 for line in cleaned_lines):  # Short items, likely a list
                answer = ", ".join(cleaned_lines)
            else:
                answer = ". ".join(cleaned_lines)
        elif cleaned_lines:
            answer = cleaned_lines[0]
        
        return answer.strip()
    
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