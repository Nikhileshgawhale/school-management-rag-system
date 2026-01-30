# Streamlit RAG System - Demo Guide for Loom

## 🎬 Quick Start for Your Demo

### Step 1: Access the Application
The Streamlit app should now be running at:
**http://localhost:8501**

Open this URL in your browser. If it's not open automatically, copy and paste the URL.

### Step 2: Initialize the System
1. In the sidebar, click the **"🚀 Initialize System"** button
2. Wait for the system to process your documents (this may take 30-60 seconds on first run)
3. You should see a green "✅ System Ready" message

### Step 3: Demo Flow (Recommended for Loom)

#### Opening (30 seconds)
- "This is a School Management RAG (Retrieval-Augmented Generation) system built with Streamlit"
- "It allows users to query school policy documents using natural language"
- "The system uses ChromaDB for vector storage, Ollama's Gemma 2B model, and hybrid search"

#### Core Features Demo (2-3 minutes)

**1. Ask a Question (30 seconds)**
- Use the example questions or type your own:
  - "After how many unexcused absences will the school contact a guardian?"
  - "What is the grading scale used by the school?"
  - "What are the consequences for cheating?"

**2. Show the Response (30 seconds)**
- Point out:
  - The AI-generated answer
  - Source document attribution
  - Processing time

**3. Show Retrieved Documents (30 seconds)**
- Expand the "Retrieved Documents" section
- Show how the system found relevant chunks from PDFs
- Highlight the relevance scores

**4. Analytics Dashboard (30 seconds)**
- Show the right sidebar:
  - Query processing times chart
  - Document source pie chart
  - Recent queries summary

**5. Multiple Queries (30 seconds)**
- Ask 2-3 more questions to show:
  - Chat history persistence
  - Real-time analytics updates
  - Different document sources

#### Technical Highlights (1 minute)
- "Built entirely with Streamlit"
- "Uses hybrid search combining semantic embeddings and keyword matching"
- "Reranking with cross-encoder models for improved relevance"
- "All processing happens locally for privacy"

#### Closing (15 seconds)
- "This demonstrates a production-ready RAG system with a beautiful Streamlit interface"
- "Perfect for document Q&A, knowledge bases, and policy management"

## 🎯 Key Talking Points

### For Streamlit Interview
1. **Streamlit Features Used:**
   - `st.session_state` for chat history persistence
   - `st.cache_resource` for efficient RAG system loading
   - Multi-column layouts for dashboard
   - Interactive widgets (buttons, checkboxes, selectboxes)
   - Real-time charts with Plotly
   - Custom CSS styling

2. **Architecture:**
   - Clean separation of concerns (RAG system, UI, config)
   - Modular design with reusable components
   - Error handling and user feedback

3. **User Experience:**
   - Intuitive interface
   - Example questions for quick start
   - Real-time feedback with spinners
   - Analytics and insights

## 📝 Sample Questions to Demo

1. "After how many unexcused absences will the school contact a guardian?"
2. "What is the grading scale used by the school?"
3. "What are the consequences for cheating?"
4. "What is the dress code policy?"
5. "How are tardies handled?"
6. "What is the makeup work policy for excused absences?"

## 🎥 Loom Recording Tips

1. **Screen Setup:**
   - Use full screen or a clean browser window
   - Close unnecessary tabs/applications
   - Ensure good lighting if showing your face

2. **Recording Flow:**
   - Start with the app already loaded (initialize before recording)
   - Speak clearly and at a moderate pace
   - Pause briefly after each action to let viewers process

3. **Highlight Features:**
   - Use your cursor to point at key elements
   - Show the sidebar controls
   - Demonstrate the chat interface
   - Show analytics updating in real-time

4. **Keep it Concise:**
   - Aim for 3-5 minutes total
   - Focus on the most impressive features
   - Show, don't just tell

## 🚀 Troubleshooting

If the app doesn't load:
1. Check that Streamlit is running (you should see output in terminal)
2. Try refreshing the browser
3. Check that Ollama is running: `ollama list`
4. Verify documents are in `data/docs/` folder

If initialization fails:
1. Check terminal for error messages
2. Ensure all PDFs in `data/docs/` are valid
3. Try restarting: Stop Streamlit (Ctrl+C) and run `streamlit run streamlit_app.py` again

## 📊 What Makes This Demo Impressive

1. **Full-Stack RAG System:** Not just a simple chatbot, but a complete document Q&A system
2. **Beautiful UI:** Professional Streamlit interface with custom styling
3. **Real Analytics:** Live charts and metrics showing system performance
4. **Production-Ready:** Error handling, loading states, user feedback
5. **Technical Depth:** Hybrid search, reranking, vector embeddings

Good luck with your demo! 🎉
