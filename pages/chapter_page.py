import streamlit as st
from modules.chapters import get_chapter_by_id
from database.db_helpers import get_chats_by_chapter, create_chat, get_exam_instances_by_user
 
EXAM_TYPES = {
    "hsc_mcq":     "HSC MCQ পরীক্ষা",
    "hsc_written": "HSC রচনামূলক পরীক্ষা",
    "du_mcq":      "ঢাকা বিশ্ববিদ্যালয় MCQ",
    "du_written":  "ঢাকা বিশ্ববিদ্যালয় রচনামূলক",
    "buet_mcq":    "বুয়েট MCQ",
    "buet_written":"বুয়েট রচনামূলক",
}
 
def show_chapter():
    ch_id = st.session_state.current_chapter_id
    ch = get_chapter_by_id(ch_id)
    if not ch:
        st.error("অধ্যায় পাওয়া যায়নি।")
        return
 
    st.title(f"{ch['icon']} {ch['name']}")
    st.caption(ch["name_en"])
    st.divider()
 
    tab1, tab2, tab3 = st.tabs(["💬 AI চ্যাট", "📝 নোট", "📋 পরীক্ষা"])
 
    # ── TAB 1: Chat ───────────────────────────────────────────────────────────
    with tab1:
        col1, col2 = st.columns([1, 2])
 
        with col1:
            st.subheader("চ্যাট তালিকা")
            if st.button("➕ নতুন চ্যাট", use_container_width=True, type="primary"):
                chat_id = create_chat(st.session_state.user_id, ch_id)
                st.session_state.current_chat_id = chat_id
                st.session_state.current_page = "chat"
                st.rerun()
 
            chats = get_chats_by_chapter(st.session_state.user_id, ch_id)
            if not chats:
                st.info("কোনো চ্যাট নেই। নতুন চ্যাট শুরু করুন।")
            else:
                for chat in chats:
                    col_a, col_b = st.columns([4, 1])
                    with col_a:
                        if st.button(f"💬 {chat['title'][:25]}", key=f"open_chat_{chat['id']}", use_container_width=True):
                            st.session_state.current_chat_id = chat["id"]
                            st.session_state.current_page = "chat"
                            st.rerun()
                    with col_b:
                        st.caption(chat["created_at"][:10])
 
        with col2:
            st.subheader("চ্যাট নির্বাচন করুন")
            st.info("বাম পাশ থেকে একটি চ্যাট নির্বাচন করুন অথবা নতুন চ্যাট শুরু করুন।")
 
    # ── TAB 2: Notes ─────────────────────────────────────────────────────────
    with tab2:
        st.subheader("📝 এই অধ্যায়ের নোট")
        if st.button("📝 সব নোট দেখুন", use_container_width=True):
            st.session_state.current_page = "notes"
            st.rerun()
 
    # ── TAB 3: Exams ─────────────────────────────────────────────────────────
    with tab3:
        st.subheader("📋 পরীক্ষা শুরু করুন")
        st.info("একটি পরীক্ষার ধরন নির্বাচন করুন:")
 
        cols = st.columns(2)
        for idx, (etype, elabel) in enumerate(EXAM_TYPES.items()):
            with cols[idx % 2]:
                with st.container(border=True):
                    st.markdown(f"**{elabel}**")
                    if st.button(f"পরীক্ষা দিন →", key=f"exam_{etype}", use_container_width=True):
                        st.session_state.selected_exam_type = etype
                        st.session_state.current_page = "exam"
                        st.rerun()