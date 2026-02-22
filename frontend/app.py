import os
import streamlit as st
import requests
from dotenv import load_dotenv

load_dotenv()

# White form box styling with dark blue background
st.markdown(
    """
    <style>
    /* Dark blue background for entire app */
    .stApp {
        background-color:#1F4E79;
        color: #ffffff;
    }
    
    /* White form box */
    .stForm {
        background-color: #f2f2f2;
        border-radius: 1px;
        height:350px;
        padding: 2rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    .stForm input, .stForm textarea {
        background-color: #e6e6e6;
        border: 1px solid #dee2e6;
        border-radius: 8px;
        height: 200px;
       
        color: #000000;
    }
    
    .stForm label {
        color: #000000;
        font-weight: 800;
    }
    
    /* Text styling for readability on dark background */
    h1, h2, h3 {
        color: #ffffff;
    }
    
    .stMarkdown {
        color: #ffffff;
    }
    
  
    
    /* Result cards styling */
    .result-card {
        background-color: #e6e6e6;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    .result-title {
        color: #1e40af;
        font-weight: 700;
        font-size: 1.1rem;
        margin-bottom: 1rem;
    }
    
    .result-label {
        color: #000000;
        font-weight: 700;
        margin-top: 0.75rem;
        margin-bottom: 0.25rem;
    }
    
    .result-text {
        color: #333333;
        margin-bottom: 0.5rem;
        line-height: 1.5;
    }
    
    .result-score {
        color: #666666;
        font-size: 0.9rem;
        margin-top: 0.75rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.title("⚖️ Smart Legal Query System")

with st.form("query_form"):
    description = st.text_area("Describe your scenario and get relevant Indian legal provisions.", height=150)
    limit = st.slider("Max results", min_value=1, max_value=20, value=5)
    submitted = st.form_submit_button("Analyze")

if submitted and description:
    st.write("Searching...")
    try:
        resp = requests.post(
            f"{API_URL}/search/",
            json={"description": description, "limit": limit},
        )
        data = resp.json()
        if resp.status_code == 200:
            results = data.get("results", [])
            if results:
                st.markdown("## Relevant Sections Found:")
                st.markdown("")
                for item in results:
                    st.markdown(
                        f"""
                        <div class="result-card">
                            <div class="result-title">IPC {item['section']} - {item['act_name']}</div>
                            <div class="result-label">Description:</div>
                            <div class="result-text">{item['explanation']}</div>
                            <div class="result-label">Punishment:</div>
                            <div class="result-text">{item.get('punishment', 'None specified')}</div>
                            <div class="result-score">Similarity Score: {item['score']:.2f}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
            else:
                st.info("No matching sections found. Try adjusting your description.")
        else:
            st.error(data.get("detail", "Error"))
    except Exception as e:
        st.error(f"Failed to contact API: {e}")

st.markdown("---")
st.markdown("**Disclaimer:** This platform provides informational insights only and does not constitute legal advice.")
