import streamlit as st
from database.db_helpers import get_notes_by_user, delete_note
from modules.chapters import get_chapter_by_id
 
def show_notes():
    st.title("📝 আমার সব নোট")
    st.divider()
 
    user_id = st.session_state.user_id
    notes   = get_notes_by_user(user_id)
 
    if not notes:
        st.info("কোনো নোট নেই। চ্যাট থেকে 'নোট তৈরি করুন' বোতাম চাপুন।")
        return
 
    for note in notes:
        ch = get_chapter_by_id(note["chapter_id"]) if note["chapter_id"] else None
        ch_label = ch["name"] if ch else "সাধারণ"
 
        with st.expander(f"📄 {note['title']} | {ch_label} | {note['created_at'][:10]}"):
            st.markdown(note["content"])
 
            col1, col2 = st.columns([1, 1])
            with col1:
                # Download as .txt
                st.download_button(
                    label="⬇️ ডাউনলোড (.txt)",
                    data=note["content"].encode("utf-8"),
                    file_name=f"note_{note['id']}.txt",
                    mime="text/plain",
                    key=f"dl_{note['id']}"
                )
            with col2:
                if st.button("🗑️ মুছুন", key=f"del_note_{note['id']}"):
                    delete_note(note["id"])
                    st.success("নোট মুছে ফেলা হয়েছে।")
                    st.rerun()