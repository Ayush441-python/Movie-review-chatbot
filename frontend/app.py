import os
import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="CineAI", page_icon="🎬", layout="centered")

st.markdown("""
<style>
body, .stApp { background: #0a0a0a; color: #e0e0e0; font-family: 'Inter', sans-serif; }
.stTextInput input {
    background: #1a1a1a !important; border: 1px solid #333 !important;
    border-radius: 8px !important; color: #fff !important; font-size: 16px !important;
}
.stTextInput input:focus { border-color: #E50914 !important; outline: none !important; }
.stButton > button {
    background: #E50914 !important; color: #fff !important; border: none !important;
    border-radius: 8px !important; font-weight: 600 !important; width: 100% !important;
    padding: 12px !important;
}
.stButton > button:hover { background: #ff2030 !important; }
</style>
""", unsafe_allow_html=True)

# ── Header ──
st.markdown("## 🎬 CineAI")
st.markdown("*AI-powered movie reviews and analysis*")
st.divider()

# ── Search ──
movie_name = st.text_input("Movie title", placeholder="e.g. Inception, Parasite…")
search = st.button("Analyze →")

# ── Review ──
if search and movie_name:
    with st.spinner("Analyzing…"):
        try:
            res = requests.post(
                f"{BACKEND_URL}/movie/invoke",
                json={"input": {"name": movie_name}},
                timeout=30
            )
            if res.status_code == 200:
                st.success(f"**{movie_name}**")
                st.write(res.json()["output"])
            else:
                st.error("Backend returned an error. Is it running on port 8000?")
        except Exception as e:
            st.error(f"Backend not reachable: {e}")

elif search and not movie_name:
    st.warning("Enter a movie title first.")

st.divider()

# ── Chat ──
with st.expander("💬 Chat with CineBot"):
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Ask about any movie…")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        try:
            res = requests.post(
                f"{BACKEND_URL}/movie/invoke",
                json={"input": {"name": prompt}},
                timeout=30
            )
            answer = res.json()["output"]
        except Exception:
            answer = "⚠️ Backend not reachable."
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.rerun()