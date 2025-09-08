"""
Analytics Page for School Management RAG System
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json

st.set_page_config(
    page_title="Analytics - School RAG",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Analytics Dashboard")
st.markdown("---")

# Check if chat history exists
if 'chat_history' not in st.session_state or not st.session_state.chat_history:
    st.info("📝 No query data available yet. Go to the main page and ask some questions to see analytics!")
    st.stop()

# Get data
chat_history = st.session_state.chat_history
df = pd.DataFrame(chat_history)

# Overview metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Queries",
        len(chat_history),
        delta=f"+{len([c for c in chat_history if 'timestamp' in c])}"
    )

with col2:
    avg_time = df['processing_time'].mean() if 'processing_time' in df.columns else 0
    st.metric(
        "Avg Response Time",
        f"{avg_time:.2f}s",
        delta=f"{avg_time - df['processing_time'].iloc[0]:.2f}s" if len(df) > 1 else None
    )

with col3:
    unique_sources = df['source'].nunique() if 'source' in df.columns else 0
    st.metric(
        "Documents Used",
        unique_sources,
        delta=None
    )

with col4:
    success_rate = len([c for c in chat_history if c.get('source') != 'null']) / len(chat_history) * 100
    st.metric(
        "Success Rate",
        f"{success_rate:.1f}%",
        delta=None
    )

st.markdown("---")

# Charts
col1, col2 = st.columns(2)

with col1:
    # Processing time trend
    if 'processing_time' in df.columns:
        fig_time = px.line(
            df.reset_index(),
            x='index',
            y='processing_time',
            title="Response Time Trend",
            labels={'index': 'Query Number', 'processing_time': 'Processing Time (s)'}
        )
        fig_time.update_traces(mode='lines+markers')
        st.plotly_chart(fig_time, use_container_width=True)

with col2:
    # Document source distribution
    if 'source' in df.columns:
        source_counts = df['source'].value_counts()
        fig_sources = px.pie(
            values=source_counts.values,
            names=source_counts.index,
            title="Queries by Document Source"
        )
        st.plotly_chart(fig_sources, use_container_width=True)

# Detailed analytics
st.subheader("📈 Detailed Analytics")

# Query length distribution
if chat_history:
    query_lengths = [len(chat['question']) for chat in chat_history]
    fig_lengths = px.histogram(
        x=query_lengths,
        nbins=20,
        title="Query Length Distribution",
        labels={'x': 'Query Length (characters)', 'y': 'Frequency'}
    )
    st.plotly_chart(fig_lengths, use_container_width=True)

# Time analysis
if 'timestamp' in df.columns:
    st.subheader("⏰ Time Analysis")
    
    # Add hour extraction if timestamps are available
    try:
        df['hour'] = pd.to_datetime(df['timestamp'], format='%H:%M:%S').dt.hour
        hourly_counts = df['hour'].value_counts().sort_index()
        
        fig_hourly = px.bar(
            x=hourly_counts.index,
            y=hourly_counts.values,
            title="Queries by Hour of Day",
            labels={'x': 'Hour', 'y': 'Number of Queries'}
        )
        st.plotly_chart(fig_hourly, use_container_width=True)
    except:
        st.info("Time analysis not available with current timestamp format")

# Data table
st.subheader("📋 Query History")
display_df = df[['question', 'source', 'processing_time', 'timestamp']].copy()
display_df['question'] = display_df['question'].str[:100] + '...'
display_df['processing_time'] = display_df['processing_time'].round(2)

st.dataframe(
    display_df,
    use_container_width=True,
    column_config={
        "question": "Question",
        "source": "Source Document",
        "processing_time": st.column_config.NumberColumn(
            "Processing Time (s)",
            format="%.2f"
        ),
        "timestamp": "Time"
    }
)

# Export functionality
st.markdown("---")
st.subheader("📤 Export Data")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📊 Download CSV"):
        csv = df.to_csv(index=False)
        st.download_button(
            label="💾 Download Chat History",
            data=csv,
            file_name=f"chat_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

with col2:
    if st.button("📄 Download JSON"):
        json_data = json.dumps(chat_history, indent=2)
        st.download_button(
            label="💾 Download as JSON",
            data=json_data,
            file_name=f"chat_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )

with col3:
    if st.button("🗑️ Clear All Data"):
        if st.button("⚠️ Confirm Clear", type="secondary"):
            st.session_state.chat_history = []
            st.session_state.query_count = 0
            st.success("Data cleared!")
            st.rerun() 