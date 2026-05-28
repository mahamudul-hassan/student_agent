import streamlit as st
from modules.chat import get_ai_response
from modules.notes import generate_note_from_chat
from database.db_helpers import (
    get_messages, add_message, update_chat_title, delete_chat,
    get_chats_by_chapter
)
from modules.chapters import get_chapter_by_id
 
def show_chat():
    chat_id    = st.session_state.current_chat_id
    ch_id      = st.session_state.current_chapter_id
    user_id    = st.session_state.user_id
    chapter    = get_chapter_by_id(ch_id)
    ch_name    = chapter["name"] if chapter else "অজানা অধ্যায়"
 
    if not chat_id:
        st.error("কোনো চ্যাট নির্বাচন করা হয়নি।")
        return
 
    # ── Header ───────────────────────────────────────────────────────────────
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        st.subheader(f"💬 চ্যাট — {ch_name}")
    with col2:
        if st.button("📝 নোট তৈরি করুন"):
            with st.spinner("নোট তৈরি হচ্ছে..."):
                note = generate_note_from_chat(chat_id, user_id, ch_id, ch_name)
                if note:
                    st.success(f"নোট সংরক্ষিত হয়েছে: {note['title']}")
                else:
                    st.warning("কোনো বার্তা নেই — প্রথমে প্রশ্ন করুন।")
    with col3:
        if st.button("🗑️ চ্যাট মুছুন"):
            delete_chat(chat_id)
            st.session_state.current_chat_id = None
            st.session_state.current_page = "chapter"
            st.rerun()
 
    st.divider()
 
    # ── Source legend ─────────────────────────────────────────────────────────
    st.markdown(
        '<span class="badge badge-book">📘 পাঠ্যপুস্তক</span> &nbsp; '
        '<span class="badge badge-ai">🤖 AI উত্তর</span>',
        unsafe_allow_html=True
    )
    st.divider()
 
    # ── Message display ───────────────────────────────────────────────────────
    messages = get_messages(chat_id)
    for msg in messages:
        if msg["role"] == "user":
            with st.chat_message("user"):
                st.write(msg["content"])
        else:
            badge = "📘" if msg["source_type"] == "book" else "🤖"
            with st.chat_message("assistant"):
                st.markdown(f"{badge} {msg['content']}")
 
    # ── Input ─────────────────────────────────────────────────────────────────
    question = st.chat_input("আপনার প্রশ্ন লিখুন...")
    if question:
        # Save user message
        add_message(chat_id, "user", question, "user")
 
        # If first message, update chat title
        if not messages:
            title = question[:40] + ("..." if len(question) > 40 else "")
            update_chat_title(chat_id, title)
 
        # Get AI response
        with st.spinner("উত্তর খোঁজা হচ্ছে..."):
            answer, source_type = get_ai_response(question, ch_id)
 
        # Save assistant message
        add_message(chat_id, "assistant", answer, source_type)
        st.rerun()