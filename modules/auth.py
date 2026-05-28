import streamlit as st
import bcrypt
from database.db_helpers import create_user, get_user_by_username
 
def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
 
def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())
 
def show_auth_page():
    """Render login / signup page."""
    st.markdown("""
    <div style="text-align:center; padding: 40px 0 20px 0;">
        <h1 style="font-size:3em;">⚛️</h1>
        <h2 style="color:#4a90d9;">Physics First Paper</h2>
        <p style="color:#aaa;">HSC পদার্থবিজ্ঞান AI লার্নিং প্ল্যাটফর্ম</p>
    </div>
    """, unsafe_allow_html=True)
 
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        tab1, tab2 = st.tabs(["🔐 লগইন", "📝 নিবন্ধন"])
 
        with tab1:
            st.subheader("লগইন করুন")
            username = st.text_input("ব্যবহারকারীর নাম", key="login_user")
            password = st.text_input("পাসওয়ার্ড", type="password", key="login_pass")
            if st.button("লগইন", use_container_width=True, type="primary"):
                if not username or not password:
                    st.error("সব ঘর পূরণ করুন।")
                else:
                    user = get_user_by_username(username)
                    if user and verify_password(password, user["password"]):
                        st.session_state.logged_in = True
                        st.session_state.user_id = user["id"]
                        st.session_state.username = user["username"]
                        st.success("লগইন সফল হয়েছে!")
                        st.rerun()
                    else:
                        st.error("ভুল ব্যবহারকারীর নাম বা পাসওয়ার্ড।")
 
        with tab2:
            st.subheader("নতুন অ্যাকাউন্ট তৈরি করুন")
            new_user = st.text_input("ব্যবহারকারীর নাম", key="reg_user")
            new_pass = st.text_input("পাসওয়ার্ড", type="password", key="reg_pass")
            confirm  = st.text_input("পাসওয়ার্ড নিশ্চিত করুন", type="password", key="reg_confirm")
            if st.button("নিবন্ধন করুন", use_container_width=True, type="primary"):
                if not new_user or not new_pass:
                    st.error("সব ঘর পূরণ করুন।")
                elif new_pass != confirm:
                    st.error("পাসওয়ার্ড মেলেনি।")
                elif len(new_pass) < 6:
                    st.error("পাসওয়ার্ড কমপক্ষে ৬ অক্ষরের হতে হবে।")
                else:
                    hashed = hash_password(new_pass)
                    success = create_user(new_user, hashed)
                    if success:
                        st.success("অ্যাকাউন্ট তৈরি হয়েছে! এখন লগইন করুন।")
                    else:
                        st.error("এই ব্যবহারকারীর নাম ইতিমধ্যে নেওয়া হয়েছে।")
 