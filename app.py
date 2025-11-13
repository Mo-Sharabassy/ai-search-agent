import streamlit as st
import asyncio
from main import graph
import os
from dotenv import load_dotenv

load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="AI Search Agent",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .search-box {
        margin: 2rem 0;
    }
    .result-section {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .stButton > button {
        background-color: #1f77b4;
        color: white;
        border-radius: 0.5rem;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🔍 AI Search Agent</h1>', unsafe_allow_html=True)
    st.markdown("**Multi-Source Research Agent** - Get comprehensive answers from Google, Bing, and Reddit")
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This AI Search Agent performs parallel searches across:
        - 🔍 **Google Search**
        - 🔎 **Bing Search** 
        - 📱 **Reddit Discussions**
        
        It then analyzes and synthesizes all results to provide you with comprehensive, well-researched answers.
        """)
        
        st.header("🚀 How it works")
        st.markdown("""
        1. Enter your question
        2. Agent searches multiple sources simultaneously
        3. AI analyzes each source
        4. Results are synthesized into a final answer
        """)

    # Main search interface
    st.markdown('<div class="search-box">', unsafe_allow_html=True)
    
    # Input form
    with st.form("search_form"):
        user_question = st.text_area(
            "What would you like to research?",
            placeholder="e.g., What are the latest trends in artificial intelligence?",
            height=100,
            help="Enter any question you'd like researched across multiple sources"
        )
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            submitted = st.form_submit_button("🔍 Start Research", use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

    # Process the search when form is submitted
    if submitted and user_question:
        # Show progress
        progress_container = st.container()
        with progress_container:
            st.info("🚀 Starting parallel research process...")
            
            # Create progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Initialize state
            state = {
                "messages": [{"role": "user", "content": user_question}],
                "user_question": user_question,
                "google_results": None,
                "bing_results": None,
                "reddit_results": None,
                "selected_reddit_urls": None,
                "reddit_post_data": None,
                "google_analysis": None,
                "bing_analysis": None,  
                "reddit_analysis": None,
                "final_answer": None
            }
            
            try:
                # Update progress as we go
                status_text.text("Launching Google, Bing, and Reddit searches...")
                progress_bar.progress(20)
                
                # Run the graph
                final_state = graph.invoke(state)
                
                progress_bar.progress(100)
                status_text.text("Research complete! ✅")
                
                # Clear progress indicators after a short delay
                import time
                time.sleep(1)
                progress_container.empty()
                
                # Display results
                if final_state.get("final_answer"):
                    st.markdown('<div class="result-section">', unsafe_allow_html=True)
                    st.header("🎯 Final Research Summary")
                    st.markdown(final_state.get("final_answer"))
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Optional: Show individual analyses in expanders
                    with st.expander("📊 Detailed Analysis Breakdown"):
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            if final_state.get("google_analysis"):
                                st.subheader("🔍 Google Analysis")
                                st.write(final_state.get("google_analysis"))
                        
                        with col2:
                            if final_state.get("bing_analysis"):
                                st.subheader("🔎 Bing Analysis")
                                st.write(final_state.get("bing_analysis"))
                        
                        with col3:
                            if final_state.get("reddit_analysis"):
                                st.subheader("📱 Reddit Analysis")
                                st.write(final_state.get("reddit_analysis"))
                
            except Exception as e:
                st.error(f"❌ An error occurred during research: {str(e)}")
                st.info("Please try again or contact support if the issue persists.")

    elif submitted and not user_question:
        st.warning("⚠️ Please enter a question to research!")

if __name__ == "__main__":
    main()