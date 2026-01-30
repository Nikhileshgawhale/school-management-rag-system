"""
Streamlit Web Interface for School Management RAG System
"""
import warnings
import os

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore', category=FutureWarning, module='huggingface_hub')
os.environ['CHROMA_TELEMETRY_DISABLED'] = '1'

import streamlit as st
import json
import time
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from rag_system import SchoolManagementRAG
import config

# Page configuration
st.set_page_config(
    page_title="School Management RAG System",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background-color: #f0f2f6;
        margin-left: 20%;
    }
    .assistant-message {
        background-color: #e8f4fd;
        margin-right: 20%;
    }
    .document-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .metric-card {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 0.5rem;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
def init_session_state():
    if 'rag_system' not in st.session_state:
        st.session_state.rag_system = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'system_initialized' not in st.session_state:
        st.session_state.system_initialized = False
    if 'query_count' not in st.session_state:
        st.session_state.query_count = 0

@st.cache_resource
def load_rag_system():
    """Load and initialize the RAG system"""
    try:
        rag = SchoolManagementRAG()
        if rag.initialize_system():
            return rag, True, "System initialized successfully!"
        else:
            return None, False, "Failed to initialize system"
    except Exception as e:
        return None, False, f"Error initializing system: {str(e)}"

def display_chat_message(role, message, timestamp=None):
    """Display a chat message with styling"""
    if timestamp is None:
        timestamp = datetime.now().strftime("%H:%M:%S")
    
    css_class = "user-message" if role == "user" else "assistant-message"
    icon = "👤" if role == "user" else "🤖"
    
    st.markdown(f"""
    <div class="chat-message {css_class}">
        <div><strong>{icon} {role.title()}</strong> <small>{timestamp}</small></div>
        <div style="margin-top: 0.5rem;">{message}</div>
    </div>
    """, unsafe_allow_html=True)

def display_search_results(results):
    """Display search results in an expandable format"""
    if not results:
        st.warning("No documents found for this query.")
        return
    
    st.subheader("📄 Retrieved Documents")
    
    for i, result in enumerate(results, 1):
        with st.expander(f"Document {i}: {result['doc_id']} (Score: {result['score']:.4f})"):
            st.markdown(f"**Document:** `{result['doc_id']}`")
            st.markdown(f"**Relevance Score:** {result['score']:.4f}")
            st.markdown(f"**Content Preview:**")
            st.text(result['content'][:500] + "..." if len(result['content']) > 500 else result['content'])

def main():
    init_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🏫 School Management RAG System</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ System Control")
        
        # Initialize system
        if st.button("🚀 Initialize System", type="primary"):
            with st.spinner("Initializing RAG system..."):
                rag, success, message = load_rag_system()
                if success:
                    st.session_state.rag_system = rag
                    st.session_state.system_initialized = True
                    st.success(message)
                else:
                    st.error(message)
        
        # System status
        if st.session_state.system_initialized:
            st.success("✅ System Ready")
            
            # Get system status
            if st.session_state.rag_system:
                status = st.session_state.rag_system.get_system_status()
                st.markdown("**System Info:**")
                st.markdown(f"- Documents: {status['vector_store'].get('document_count', 'Unknown')}")
                st.markdown(f"- LLM: {status['config']['model']}")
                st.markdown(f"- Embeddings: {status['config']['embedding_model']}")
        else:
            st.warning("⚠️ System Not Initialized")
        
        st.markdown("---")
        
        # Query settings
        st.header("🔧 Query Settings")
        show_debug = st.checkbox("Show Debug Info", value=False)
        show_search_results = st.checkbox("Show Retrieved Documents", value=True)
        search_type = st.selectbox(
            "Search Method",
            ["hybrid_rerank", "hybrid", "semantic", "keyword"],
            index=0
        )
        
        st.markdown("---")
        
        # Statistics
        st.header("📊 Statistics")
        st.metric("Total Queries", st.session_state.query_count)
        st.metric("Chat History", len(st.session_state.chat_history))
        
        # Clear history
        if st.button("🗑️ Clear Chat History"):
            st.session_state.chat_history = []
            st.session_state.query_count = 0
            st.rerun()

    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Chat interface
        st.header("💬 Chat Interface")
        
        # Display chat history
        if st.session_state.chat_history:
            for chat in st.session_state.chat_history:
                display_chat_message("user", chat['question'], chat['timestamp'])
                
                # Format assistant response
                response_text = f"**Answer:** {chat['answer']}\n\n**Source:** {chat['source']}"
                display_chat_message("assistant", response_text, chat['timestamp'])
        
        # Query input
        with st.container():
            query = st.text_input(
                "Ask a question about school policies:",
                placeholder="e.g., What is the attendance policy?",
                key="query_input"
            )
            
            col_btn1, col_btn2 = st.columns([1, 4])
            with col_btn1:
                submit_button = st.button("Send 📤", type="primary")
            
            # Example questions
            st.markdown("**💡 Example Questions:**")
            example_cols = st.columns(3)
            
            examples = [
                "After how many unexcused absences will the school contact a guardian?",
                "What is the grading scale used by the school?",
                "What are the consequences for cheating?",
                "What is the dress code policy?",
                "How are tardies handled?",
                "What is the makeup work policy for excused absences?"
            ]
            
            for i, example in enumerate(examples):
                col_idx = i % 3
                with example_cols[col_idx]:
                    if st.button(f"📝 {example[:30]}...", key=f"example_{i}"):
                        # Process the example question directly
                        if st.session_state.system_initialized:
                            with st.spinner("Processing example question..."):
                                try:
                                    start_time = time.time()
                                    result = st.session_state.rag_system.query(example)
                                    processing_time = time.time() - start_time
                                    
                                    chat_entry = {
                                        'question': example,
                                        'answer': result['answers'],
                                        'source': result['doc_id'],
                                        'timestamp': datetime.now().strftime("%H:%M:%S"),
                                        'processing_time': processing_time,
                                        'search_results': None
                                    }
                                    st.session_state.chat_history.append(chat_entry)
                                    st.session_state.query_count += 1
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"Error processing example: {str(e)}")
                        else:
                            st.error("Please initialize the system first.")
        
        # Process query
        if submit_button and query and st.session_state.system_initialized:
            with st.spinner("Processing your question..."):
                start_time = time.time()
                
                try:
                    # Get answer from RAG system
                    result = st.session_state.rag_system.query(query)
                    
                    # Get search results if requested
                    search_results = None
                    if show_search_results:
                        search_results = st.session_state.rag_system.search_documents(query, search_type)
                    
                    processing_time = time.time() - start_time
                    
                    # Add to chat history
                    chat_entry = {
                        'question': query,
                        'answer': result['answers'],
                        'source': result['doc_id'],
                        'timestamp': datetime.now().strftime("%H:%M:%S"),
                        'processing_time': processing_time,
                        'search_results': search_results
                    }
                    st.session_state.chat_history.append(chat_entry)
                    st.session_state.query_count += 1
                    
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error processing query: {str(e)}")
        
        elif submit_button and query and not st.session_state.system_initialized:
            st.error("Please initialize the system first using the sidebar.")
        
        # Show search results for the latest query
        if (st.session_state.chat_history and 
            show_search_results and 
            st.session_state.chat_history[-1].get('search_results')):
            st.markdown("---")
            display_search_results(st.session_state.chat_history[-1]['search_results'])
    
    with col2:
        # System information and analytics
        st.header("📈 Analytics")
        
        if st.session_state.chat_history:
            # Response times chart
            df_times = pd.DataFrame([
                {
                    'Query': i+1,
                    'Processing Time (s)': chat['processing_time'],
                    'Question': chat['question'][:30] + "..."
                }
                for i, chat in enumerate(st.session_state.chat_history)
            ])
            
            fig_times = px.line(
                df_times, 
                x='Query', 
                y='Processing Time (s)',
                title="Query Processing Times",
                hover_data=['Question']
            )
            fig_times.update_layout(height=300)
            st.plotly_chart(fig_times, use_container_width=True)
            
            # Document sources pie chart
            sources = [chat['source'] for chat in st.session_state.chat_history if chat['source']]
            if sources:
                source_counts = pd.Series(sources).value_counts()
                
                fig_sources = px.pie(
                    values=source_counts.values,
                    names=source_counts.index,
                    title="Queries by Document Source"
                )
                fig_sources.update_layout(height=300)
                st.plotly_chart(fig_sources, use_container_width=True)
            
            # Recent queries summary
            st.subheader("📋 Recent Queries")
            for i, chat in enumerate(reversed(st.session_state.chat_history[-5:]), 1):
                with st.expander(f"Query {len(st.session_state.chat_history) - i + 1}: {chat['question'][:40]}..."):
                    st.markdown(f"**Time:** {chat['timestamp']}")
                    st.markdown(f"**Processing:** {chat['processing_time']:.2f}s")
                    st.markdown(f"**Answer:** {chat['answer'][:200]}...")
                    st.markdown(f"**Source:** {chat['source']}")
                    
                    # JSON output
                    if show_debug:
                        st.json({
                            'question': chat['question'],
                            'answer': chat['answer'],
                            'source': chat['source']
                        })
        else:
            st.info("No queries yet. Ask a question to see analytics!")
        
        # System configuration display
        st.markdown("---")
        st.subheader("⚙️ Configuration")
        if st.session_state.system_initialized:
            config_data = {
                "Chunk Size": config.CHUNK_SIZE,
                "Chunk Overlap": config.CHUNK_OVERLAP,
                "Top K Results": config.TOP_K_RESULTS,
                "Top K Rerank": config.TOP_K_RERANK,
                "Hybrid Alpha": config.HYBRID_SEARCH_ALPHA,
                "LLM Model": config.OLLAMA_MODEL,
                "Embedding Model": config.EMBEDDING_MODEL,
                "Rerank Model": config.RERANK_MODEL
            }
            
            for key, value in config_data.items():
                st.text(f"{key}: {value}")

    # Footer
    st.markdown("---")
    st.markdown(
        "🏫 **School Management RAG System** | "
        "Built with Streamlit, ChromaDB, and Ollama | "
        "📄 [Documentation](README.md)"
    )

if __name__ == "__main__":
    main() 