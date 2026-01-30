"""
Document Explorer Page for School Management RAG System
"""
import streamlit as st
import pandas as pd
from pathlib import Path
import config

st.set_page_config(
    page_title="Documents - School RAG",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Document Explorer")
st.markdown("Browse and search through school policy documents")
st.markdown("---")

# Document overview
st.subheader("📋 Available Documents")

# Check if documents exist
docs_path = config.DOCS_PATH
if not docs_path.exists():
    st.error(f"❌ Documents directory not found: {docs_path}")
    st.stop()

# List PDF files
pdf_files = list(docs_path.glob("*.pdf"))

if not pdf_files:
    st.warning("⚠️ No PDF documents found in the documents directory.")
    st.info(f"Expected location: {docs_path}")
    st.stop()

# Display document information
col1, col2 = st.columns([2, 1])

with col1:
    # Document table
    doc_data = []
    for pdf_file in pdf_files:
        try:
            file_size = pdf_file.stat().st_size
            file_size_mb = file_size / (1024 * 1024)
            
            doc_data.append({
                "Document": pdf_file.name,
                "Size (MB)": f"{file_size_mb:.2f}",
                "Path": str(pdf_file)
            })
        except Exception as e:
            doc_data.append({
                "Document": pdf_file.name,
                "Size (MB)": "Error",
                "Path": str(pdf_file)
            })
    
    df = pd.DataFrame(doc_data)
    
    st.dataframe(
        df,
        use_container_width=True,
        column_config={
            "Document": st.column_config.TextColumn(
                "Document Name",
                width="medium"
            ),
            "Size (MB)": st.column_config.NumberColumn(
                "Size (MB)",
                format="%.2f"
            ),
            "Path": st.column_config.TextColumn(
                "File Path",
                width="large"
            )
        }
    )

with col2:
    # Document statistics
    st.subheader("📊 Document Stats")
    
    total_docs = len(pdf_files)
    total_size = sum(f.stat().st_size for f in pdf_files) / (1024 * 1024)
    
    st.metric("Total Documents", total_docs)
    st.metric("Total Size", f"{total_size:.2f} MB")
    
    # Document types (based on filename patterns)
    doc_types = {}
    for pdf_file in pdf_files:
        name = pdf_file.stem.lower()
        if "policy" in name:
            doc_types["Policies"] = doc_types.get("Policies", 0) + 1
        elif "conduct" in name:
            doc_types["Conduct"] = doc_types.get("Conduct", 0) + 1
        elif "grade" in name or "grading" in name:
            doc_types["Grading"] = doc_types.get("Grading", 0) + 1
        else:
            doc_types["Other"] = doc_types.get("Other", 0) + 1
    
    st.markdown("**Document Categories:**")
    for doc_type, count in doc_types.items():
        st.text(f"{doc_type}: {count}")

st.markdown("---")

# Document Search Interface
st.subheader("🔍 Document Search")

# Check if RAG system is available
if 'rag_system' not in st.session_state or not st.session_state.rag_system:
    st.warning("⚠️ RAG system not initialized. Please go to the main page to initialize the system for search functionality.")
else:
    col1, col2 = st.columns([3, 1])
    
    with col1:
        search_query = st.text_input(
            "Search in documents:",
            placeholder="e.g., attendance, grading, discipline",
            help="Enter keywords to search within document content"
        )
    
    with col2:
        search_method = st.selectbox(
            "Search Method",
            ["hybrid_rerank", "hybrid", "semantic", "keyword"],
            help="Choose the search algorithm"
        )
    
    if search_query:
        with st.spinner("Searching documents..."):
            try:
                # Perform search
                results = st.session_state.rag_system.search_documents(search_query, search_method)
                
                if results:
                    st.success(f"✅ Found {len(results)} relevant passages")
                    
                    # Group results by document
                    doc_results = {}
                    for result in results:
                        doc_id = result['doc_id']
                        if doc_id not in doc_results:
                            doc_results[doc_id] = []
                        doc_results[doc_id].append(result)
                    
                    # Display results by document
                    for doc_id, doc_passages in doc_results.items():
                        with st.expander(f"📄 {doc_id} ({len(doc_passages)} passages found)"):
                            for i, passage in enumerate(doc_passages, 1):
                                st.markdown(f"**Passage {i} (Score: {passage['score']:.4f})**")
                                
                                # Highlight search terms in the content
                                content = passage['content']
                                
                                # Simple highlighting (case-insensitive)
                                search_terms = search_query.lower().split()
                                highlighted_content = content
                                
                                for term in search_terms:
                                    if term in content.lower():
                                        # Find all occurrences and highlight
                                        import re
                                        pattern = re.compile(re.escape(term), re.IGNORECASE)
                                        highlighted_content = pattern.sub(
                                            lambda m: f"**{m.group()}**", 
                                            highlighted_content
                                        )
                                
                                st.markdown(highlighted_content)
                                st.markdown("---")
                
                else:
                    st.info("📝 No relevant passages found for your search query.")
                    st.markdown("**Suggestions:**")
                    st.markdown("- Try different keywords")
                    st.markdown("- Use broader search terms")
                    st.markdown("- Check spelling")
            
            except Exception as e:
                st.error(f"❌ Search error: {str(e)}")

# Document Content Preview (if system is available)
st.markdown("---")
st.subheader("👀 Document Preview")

if 'rag_system' in st.session_state and st.session_state.rag_system:
    selected_doc = st.selectbox(
        "Select a document to preview:",
        [""] + [f.name for f in pdf_files],
        help="Choose a document to see sample content"
    )
    
    if selected_doc:
        with st.spinner("Loading document preview..."):
            try:
                # Get document chunks for preview
                preview_query = "policy"  # Generic term to get some content
                results = st.session_state.rag_system.search_documents(preview_query, "keyword")
                
                # Filter results for selected document
                doc_results = [r for r in results if r['doc_id'] == selected_doc]
                
                if doc_results:
                    st.info(f"📄 Showing sample content from {selected_doc}")
                    
                    # Show first few chunks
                    for i, result in enumerate(doc_results[:3], 1):
                        with st.expander(f"Sample Section {i}"):
                            st.text(result['content'])
                
                else:
                    st.warning(f"⚠️ No content preview available for {selected_doc}")
            
            except Exception as e:
                st.error(f"❌ Preview error: {str(e)}")
else:
    st.info("💡 Initialize the RAG system on the main page to enable document content preview and search.")

# Document Management Actions
st.markdown("---")
st.subheader("🛠️ Document Management")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔄 Refresh Documents"):
        st.rerun()

with col2:
    if st.button("📊 Analyze Documents"):
        if 'rag_system' in st.session_state and st.session_state.rag_system:
            with st.spinner("Analyzing documents..."):
                try:
                    # Get system status to show document count
                    status = st.session_state.rag_system.get_system_status()
                    doc_count = status['vector_store'].get('document_count', 0)
                    
                    st.success(f"✅ Analysis complete!")
                    st.info(f"📄 {doc_count} document chunks in vector store")
                    st.info(f"📁 {len(pdf_files)} PDF files in directory")
                    
                except Exception as e:
                    st.error(f"❌ Analysis error: {str(e)}")
        else:
            st.error("❌ RAG system not available")

with col3:
    if st.button("🗂️ Document Info"):
        with st.expander("📋 Detailed Document Information", expanded=True):
            for pdf_file in pdf_files:
                try:
                    file_stats = pdf_file.stat()
                    st.markdown(f"**{pdf_file.name}**")
                    st.text(f"Size: {file_stats.st_size / 1024:.1f} KB")
                    st.text(f"Modified: {pd.to_datetime(file_stats.st_mtime, unit='s')}")
                    st.text(f"Path: {pdf_file}")
                    st.markdown("---")
                except Exception as e:
                    st.error(f"Error getting info for {pdf_file.name}: {str(e)}")

# Footer
st.markdown("---")
st.markdown(
    "💡 **Tip:** Use the search functionality to quickly find specific information "
    "across all documents. The RAG system will help you locate relevant content "
    "even if you don't know which document contains the information."
) 