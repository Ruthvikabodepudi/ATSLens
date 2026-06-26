import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

# Import custom modules
from pdf_parser import extract_text_from_pdf
from prompts import RESUME_ANALYSER_PROMPT
from utils import inject_custom_css, reset_app_state

# Load environment variables
load_dotenv()

# Configure Streamlit page layout
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom styles
inject_custom_css()

# Initialize Client using the modern Google GenAI SDK
@st.cache_resource
def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("🔑 Gemini API Key not found! Please check your .env file setup.")
        st.stop()
    return genai.Client(api_key=api_key)

try:
    client = get_gemini_client()
except Exception as e:
    st.error(f"Failed to initialize Gemini Client: {e}")
    st.stop()

# Maintain dynamic keys for file uploader resetting
if 'uploaded_file_key' not in st.session_state:
    st.session_state['uploaded_file_key'] = 0

# --- UI Sidebar ---
with st.sidebar:
    st.title("🤖 Navigation")
    st.markdown("Use this intelligent suite to contrast your resume with top Software Engineering expectations.")
    st.info("💡 **Tip:** Standard PDF documents work best. Avoid submitting scanned image files.")
    
    st.markdown("---")
    if st.button("🔄 Reset Application", use_container_width=True, type="secondary"):
        reset_app_state()
        st.rerun()

# --- Main Page Layout ---
st.title("📄 AI Resume Analyzer")
st.subheader("Optimize your profile for Software Engineering roles using Advanced AI Metrics")

# File Upload Section
uploaded_file = st.file_uploader(
    "Upload your resume (PDF format only)", 
    type=["pdf"],
    key=f"uploader_{st.session_state['uploaded_file_key']}"
)

if uploaded_file is not None:
    # Basic Validation Check
    if uploaded_file.size > 5 * 1024 * 1024:  # 5MB Limit
        st.error("📁 File size too large. Please upload a PDF smaller than 5MB.")
    else:
        st.success(f"Successfully uploaded: **{uploaded_file.name}**")
        
        # Trigger analysis action
        if st.button("🚀 Analyze Resume", type="primary", use_container_width=True):
            with st.spinner("⏳ Extracting text and performing comprehensive AI analysis... Please wait."):
                try:
                    # 1. Parse PDF Text
                    resume_text = extract_text_from_pdf(uploaded_file)
                    
                    # 2. Format custom prompt
                    formatted_prompt = RESUME_ANALYSER_PROMPT.format(resume_text=resume_text)
                    
                    # 3. Request streaming or text creation using current modern SDK format
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=formatted_prompt,
                    )
                    
                    # Save results to session state to prevent loss on re-renders
                    st.session_state['analysis_results'] = response.text
                    
                except Exception as e:
                    st.error(f"❌ An error occurred during extraction/analysis: {str(e)}")

# --- Display Results ---
if 'analysis_results' in st.session_state:
    st.markdown("---")
    st.header("📋 Comprehensive Evaluation Results")
    
    # Render the generated Markdown directly inside a structured layout
    st.markdown(st.session_state['analysis_results'])
    
    st.balloons()

# Global Footer
st.markdown("""
<div class='footer'>
    <hr>
    Built with Python, Streamlit and the Google Gemini API.
</div>
""", unsafe_allow_html=True)