import streamlit as st
import os
import sys
 
# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))
 
from database.db_setup import initialize_database
from modules.auth import show_auth_page
from pages.home import show_home
from pages.chapter_page import show_chapter
from pages.chat_page import show_chat
from pages.notes_page import show_notes
from pages.exam_page import show_exam
from pages.result_page import show_result
from pages.history_page import show_history
 
# ── Page config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Physics First Paper",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded",
)
 
# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background */
    .main { background-color: #0f1117; }
 
    /* Card style */
    .chapter-card {
        background: linear-gradient(135deg, #1e2130, #252a3a);
        border: 1px solid #3a3f5c;
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0;
        cursor: pointer;
        transition: all 0.3s;
    }
    .chapter-card:hover {
        border-color: #4a90d9;
        box-shadow: 0 4px 20px rgba(74, 144, 217, 0.3);
    }
 
    /* Exam card */
    .exam-card {
        background: linear-gradient(135deg, #1a1f35, #1e2840);
        border: 1px solid #2d4a7a;
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }
 
    /* Timer style */
    .timer-box {
        background: #1a1a2e;
        border: 2px solid #e74c3c;
        border-radius: 10px;
        padding: 10px 20px;
        text-align: center;
        font-size: 28px;
        font-weight: bold;
        color: #e74c3c;
        font-family: monospace;
    }
 
    /* Chat bubble */
    .chat-user {
        background: #1e3a5f;
        border-radius: 10px 10px 2px 10px;
        padding: 10px 14px;
        margin: 6px 0;
        text-align: right;
    }
    .chat-ai {
        background: #1e2130;
        border: 1px solid #3a3f5c;
        border-radius: 10px 10px 10px 2px;
        padding: 10px 14px;
        margin: 6px 0;
    }
 
    /* Badge */
    .badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: bold;
    }
    .badge-book { background: #1a472a; color: #4CAF50; }
    .badge-ai   { background: #2d1b69; color: #9b59b6; }
    .badge-exam { background: #1a3a5c; color: #4a90d9; }
 
    /* Sidebar */
    .sidebar-title {
        font-size: 20px;
        font-weight: bold;
        color: #4a90d9;
        margin-bottom: 10px;
    }
 
    /* Hide default Streamlit menu */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)
 
# ── Init DB ──────────────────────────────────────────────────────────────────
initialize_database()
 
# ── Session state defaults ────────────────────────────────────────────────────
defaults = {
    "logged_in": False,
    "user_id": None,
    "username": None,
    "current_page": "home",
    "current_chapter_id": None,
    "current_chapter_name": None,
    "current_chat_id": None,
    "current_exam_id": None,
    "current_attempt_id": None,
    "exam_answers": {},
    "exam_start_time": None,
}
for key, val in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val
 
# ── Router ────────────────────────────────────────────────────────────────────
if not st.session_state.logged_in:
    show_auth_page()
else:
    # Sidebar navigation
    with st.sidebar:
        st.markdown('<div class="sidebar-title">⚛️ Physics First Paper</div>', unsafe_allow_html=True)
        st.markdown(f"👤 **{st.session_state.username}**")
        st.divider()
 
        if st.button("🏠 হোম", use_container_width=True):
            st.session_state.current_page = "home"
            st.rerun()
 
        if st.session_state.current_chapter_name:
            if st.button(f"📖 {st.session_state.current_chapter_name[:20]}...", use_container_width=True):
                st.session_state.current_page = "chapter"
                st.rerun()
 
        if st.button("📝 পরীক্ষার ইতিহাস", use_container_width=True):
            st.session_state.current_page = "history"
            st.rerun()
 
        st.divider()
        if st.button("🚪 লগআউট", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
 
    # Page routing
    page = st.session_state.current_page
    if page == "home":
        show_home()
    elif page == "chapter":
        show_chapter()
    elif page == "chat":
        show_chat()
    elif page == "notes":
        show_notes()
    elif page == "exam":
        show_exam()
    elif page == "result":
        show_result()
    elif page == "history":
        show_history()
    else:
        show_home()