import streamlit as st

def inject_custom_css():
    """Injects custom CSS to create modern-looking UI cards and clean structure."""
    st.markdown("""
        <style>
        /* Card Container Styling */
        .metric-card {
            background-color: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            border-left: 5px solid #4A90E2;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            margin-bottom: 20px;
        }
        /* Footer custom alignment */
        .footer {
            text-align: center;
            color: #888888;
            padding: 20px;
            font-size: 0.8rem;
        }
        </style>
    """, unsafe_allow_html=True)

def reset_app_state():
    """Clears the session variables to start fresh."""
    if 'analysis_results' in st.session_state:
        del st.session_state['analysis_results']
    if 'uploaded_file_key' in st.session_state:
        st.session_state['uploaded_file_key'] += 1
    else:
        st.session_state['uploaded_file_key'] = 1