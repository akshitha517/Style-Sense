import streamlit as st
import requests

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Style Sense – AI Fashion Stylist",
    page_icon="✨",
    layout="centered"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }

    /* Gradient background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        min-height: 100vh;
    }

    /* Title */
    .main-title {
        font-size: 3.2rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(90deg, #ff6fd8, #3813c2, #ee0979);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 4px;
    }

    /* Subtitle */
    .sub-title {
        font-size: 1.1rem;
        color: #c0b3e8;
        text-align: center;
        margin-bottom: 28px;
        letter-spacing: 0.5px;
    }

    /* Divider */
    .divider {
        height: 2px;
        background: linear-gradient(90deg, #ff6fd8, #3813c2);
        border: none;
        border-radius: 2px;
        margin: 16px 0 28px 0;
    }

    /* Text area */
    .stTextArea textarea {
        background-color: rgba(255,255,255,0.07) !important;
        color: #f0eaff !important;
        border: 1px solid rgba(255,111,216,0.4) !important;
        border-radius: 12px !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: 1rem !important;
    }

    /* Button */
    .stButton > button {
        width: 100%;
        border-radius: 30px;
        background: linear-gradient(90deg, #ee0979, #ff6a00);
        color: white;
        font-weight: 700;
        font-size: 1.05rem;
        padding: 0.65rem 1rem;
        border: none;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(238,9,121,0.4);
        letter-spacing: 0.5px;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 30px rgba(238,9,121,0.6);
        background: linear-gradient(90deg, #ff6a00, #ee0979);
    }

    /* Result card */
    .result-card {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,111,216,0.25);
        border-radius: 16px;
        padding: 24px 28px;
        color: #f0eaff;
        font-size: 1rem;
        line-height: 1.7;
        margin-top: 20px;
        backdrop-filter: blur(8px);
    }

    /* Label text */
    .stTextArea label, .stExpander summary {
        color: #d0bfff !important;
        font-weight: 600;
    }

    /* Expander */
    .stExpander {
        background: rgba(255,255,255,0.05) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255,111,216,0.2) !important;
    }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<p class="main-title">✨ Style Sense</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Your Personal Generative AI Fashion Stylist</p>', unsafe_allow_html=True)
st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── Backend URL ───────────────────────────────────────────────────────────────
BACKEND_URL = "http://localhost:8000/recommend"

# ── How it works ──────────────────────────────────────────────────────────────
with st.expander("ℹ️ How it works"):
    st.markdown("""
    Describe where you're going, what the weather is like, or your current mood!  
    Our AI stylist will generate a **complete, personalized outfit** tailored just for you — covering:
    - 👕 **Top** · 👖 **Bottom** · 👟 **Footwear** · 👜 **Accessories** · 💡 **Style Tip**
    """)

# ── Input ─────────────────────────────────────────────────────────────────────
user_scenario = st.text_area(
    "What are you dressing up for?",
    placeholder="e.g., A casual summer beach party in Miami. I want to look stylish but feel comfortable.",
    height=130
)

# ── Action Button ─────────────────────────────────────────────────────────────
if st.button("✨  Get My Outfit Recommendation"):
    if user_scenario.strip():
        with st.spinner("Analyzing trends and curating your look... ✨"):
            try:
                response = requests.post(
                    BACKEND_URL,
                    json={"prompt": user_scenario},
                    timeout=60
                )

                if response.status_code == 200:
                    recommendation = response.json().get("recommendation", "No recommendation received.")
                    st.success("🎉 Your personalized style guide is ready!")
                    st.markdown(
                        f'<div class="result-card">{recommendation.replace(chr(10), "<br>")}</div>',
                        unsafe_allow_html=True
                    )
                else:
                    error_msg = response.json().get("detail", "Unknown error occurred.")
                    st.error(f"⚠️ Backend Error: {error_msg}")

            except requests.exceptions.ConnectionError:
                st.error(
                    "🔌 Cannot connect to the backend.  \n"
                    "Make sure the FastAPI server is running:  \n"
                    "`uvicorn backend:app --reload`"
                )
            except requests.exceptions.Timeout:
                st.error("⏱️ Request timed out. The model may be loading — please try again in a moment.")
            except Exception as e:
                st.error(f"An unexpected error occurred: {str(e)}")
    else:
        st.warning("👗 Please describe your occasion or style goal first!")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    '<p style="text-align:center; color:#776a9e; font-size:0.8rem;">Powered by Qwen2.5 · Hugging Face · FastAPI · Streamlit</p>',
    unsafe_allow_html=True
)
