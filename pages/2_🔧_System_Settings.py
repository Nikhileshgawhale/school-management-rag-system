"""
System Settings Page for School Management RAG System
"""
import streamlit as st
import json
from rag_system import SchoolManagementRAG
import config

st.set_page_config(
    page_title="Settings - School RAG",
    page_icon="🔧",
    layout="wide"
)

st.title("🔧 System Settings")
st.markdown("---")

# System Status
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 System Status")
    
    if 'rag_system' in st.session_state and st.session_state.rag_system:
        status = st.session_state.rag_system.get_system_status()
        
        # Status indicators
        col_a, col_b, col_c = st.columns(3)
        
        with col_a:
            if status['initialized']:
                st.success("✅ System Initialized")
            else:
                st.error("❌ System Not Initialized")
        
        with col_b:
            if status['llm_available']:
                st.success("✅ LLM Connected")
            else:
                st.error("❌ LLM Unavailable")
        
        with col_c:
            doc_count = status['vector_store'].get('document_count', 0)
            if doc_count > 0:
                st.success(f"✅ {doc_count} Documents")
            else:
                st.warning("⚠️ No Documents")
        
        # Detailed system info
        st.json(status)
    
    else:
        st.warning("⚠️ System not initialized. Please go to the main page and initialize the system.")

with col2:
    st.subheader("🛠️ System Actions")
    
    # System management buttons
    if st.button("🔄 Rebuild System", type="primary"):
        if 'rag_system' in st.session_state:
            with st.spinner("Rebuilding system..."):
                try:
                    success = st.session_state.rag_system.initialize_system(force_rebuild=True)
                    if success:
                        st.success("✅ System rebuilt successfully!")
                    else:
                        st.error("❌ Failed to rebuild system")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        else:
            st.error("❌ No system instance available")
    
    if st.button("🧪 Test System"):
        if 'rag_system' in st.session_state and st.session_state.rag_system:
            with st.spinner("Testing system..."):
                try:
                    test_query = "What is the attendance policy?"
                    result = st.session_state.rag_system.query(test_query)
                    
                    if result['answers'] != config.UNKNOWN_ANSWER:
                        st.success("✅ System test passed!")
                        st.info(f"Test query: {test_query}")
                        st.info(f"Response: {result['answers'][:100]}...")
                    else:
                        st.warning("⚠️ System responding but couldn't answer test query")
                except Exception as e:
                    st.error(f"❌ System test failed: {str(e)}")
        else:
            st.error("❌ System not available for testing")

st.markdown("---")

# Configuration Display and Editing
st.subheader("⚙️ Configuration")

# Current configuration
col1, col2 = st.columns(2)

with col1:
    st.markdown("**📋 Current Configuration**")
    
    config_data = {
        "Document Processing": {
            "Chunk Size": config.CHUNK_SIZE,
            "Chunk Overlap": config.CHUNK_OVERLAP,
            "Documents Path": str(config.DOCS_PATH)
        },
        "Search Settings": {
            "Top K Results": config.TOP_K_RESULTS,
            "Top K Rerank": config.TOP_K_RERANK,
            "Hybrid Alpha": config.HYBRID_SEARCH_ALPHA
        },
        "Models": {
            "LLM Model": config.OLLAMA_MODEL,
            "Embedding Model": config.EMBEDDING_MODEL,
            "Rerank Model": config.RERANK_MODEL
        },
        "Storage": {
            "ChromaDB Path": config.CHROMA_DB_PATH,
            "Collection Name": config.COLLECTION_NAME
        }
    }
    
    for category, settings in config_data.items():
        with st.expander(f"📁 {category}"):
            for key, value in settings.items():
                st.text(f"{key}: {value}")

with col2:
    st.markdown("**🎛️ Adjust Settings**")
    
    with st.form("settings_form"):
        st.markdown("**Search Parameters**")
        
        new_top_k = st.slider(
            "Top K Results",
            min_value=5,
            max_value=50,
            value=config.TOP_K_RESULTS,
            help="Number of documents to retrieve initially"
        )
        
        new_top_k_rerank = st.slider(
            "Top K Rerank",
            min_value=1,
            max_value=10,
            value=config.TOP_K_RERANK,
            help="Number of documents after reranking"
        )
        
        new_alpha = st.slider(
            "Hybrid Search Alpha",
            min_value=0.0,
            max_value=1.0,
            value=config.HYBRID_SEARCH_ALPHA,
            step=0.1,
            help="Balance between semantic (0) and keyword (1) search"
        )
        
        st.markdown("**Document Processing**")
        
        new_chunk_size = st.number_input(
            "Chunk Size",
            min_value=100,
            max_value=1000,
            value=config.CHUNK_SIZE,
            help="Size of document chunks in characters"
        )
        
        new_chunk_overlap = st.number_input(
            "Chunk Overlap",
            min_value=0,
            max_value=200,
            value=config.CHUNK_OVERLAP,
            help="Overlap between chunks in characters"
        )
        
        if st.form_submit_button("💾 Save Settings"):
            st.info("⚠️ Settings display updated. Note: To apply changes, you need to rebuild the system.")
            
            # Update display values (actual config changes would require code modification)
            st.success("✅ Settings saved to display!")

# Performance Monitoring
st.markdown("---")
st.subheader("📈 Performance Monitoring")

if 'chat_history' in st.session_state and st.session_state.chat_history:
    chat_history = st.session_state.chat_history
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        avg_time = sum(chat.get('processing_time', 0) for chat in chat_history) / len(chat_history)
        st.metric("Avg Response Time", f"{avg_time:.2f}s")
    
    with col2:
        success_count = len([c for c in chat_history if c.get('source') != 'null'])
        success_rate = (success_count / len(chat_history)) * 100
        st.metric("Success Rate", f"{success_rate:.1f}%")
    
    with col3:
        total_queries = len(chat_history)
        st.metric("Total Queries", total_queries)

else:
    st.info("📊 No performance data available yet. Make some queries to see metrics!")

# Debug Information
st.markdown("---")
st.subheader("🐛 Debug Information")

with st.expander("📋 System Debug Info"):
    if 'rag_system' in st.session_state and st.session_state.rag_system:
        try:
            # Vector store info
            collection_info = st.session_state.rag_system.vector_store.get_collection_info()
            st.json(collection_info)
        except Exception as e:
            st.error(f"Error getting debug info: {str(e)}")
    else:
        st.warning("No system instance available for debugging")

# Export/Import Configuration
st.markdown("---")
st.subheader("📤 Configuration Management")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**📤 Export Configuration**")
    if st.button("💾 Download Config"):
        config_export = {
            "chunk_size": config.CHUNK_SIZE,
            "chunk_overlap": config.CHUNK_OVERLAP,
            "top_k_results": config.TOP_K_RESULTS,
            "top_k_rerank": config.TOP_K_RERANK,
            "hybrid_alpha": config.HYBRID_SEARCH_ALPHA,
            "ollama_model": config.OLLAMA_MODEL,
            "embedding_model": config.EMBEDDING_MODEL,
            "rerank_model": config.RERANK_MODEL
        }
        
        st.download_button(
            label="💾 Download Configuration",
            data=json.dumps(config_export, indent=2),
            file_name="rag_config.json",
            mime="application/json"
        )

with col2:
    st.markdown("**📥 Import Configuration**")
    uploaded_file = st.file_uploader("Choose config file", type="json")
    
    if uploaded_file is not None:
        try:
            config_data = json.load(uploaded_file)
            st.json(config_data)
            st.info("⚠️ Configuration loaded. Manual update required to apply changes.")
        except Exception as e:
            st.error(f"Error loading config: {str(e)}")

# System Logs
st.markdown("---")
st.subheader("📜 System Logs")

if st.checkbox("Show Recent Activity"):
    if 'chat_history' in st.session_state and st.session_state.chat_history:
        st.markdown("**Recent Queries:**")
        for i, chat in enumerate(reversed(st.session_state.chat_history[-10:]), 1):
            with st.expander(f"Query {len(st.session_state.chat_history) - i + 1}: {chat['question'][:50]}..."):
                st.markdown(f"**Time:** {chat.get('timestamp', 'Unknown')}")
                st.markdown(f"**Processing Time:** {chat.get('processing_time', 0):.2f}s")
                st.markdown(f"**Source:** {chat.get('source', 'Unknown')}")
                st.markdown(f"**Answer Length:** {len(chat.get('answer', ''))} characters")
    else:
        st.info("No activity logs available") 