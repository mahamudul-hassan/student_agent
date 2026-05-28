import streamlit as st
from modules.chapters import CHAPTERS
 
def show_home():
    st.title("⚛️ Physics First Paper")
    st.subheader("HSC পদার্থবিজ্ঞান ১ম পত্র — অধ্যায় নির্বাচন করুন")
    st.divider()
 
    cols_per_row = 3
    for i in range(0, len(CHAPTERS), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, col in enumerate(cols):
            idx = i + j
            if idx < len(CHAPTERS):
                ch = CHAPTERS[idx]
                with col:
                    with st.container(border=True):
                        st.markdown(f"### {ch['icon']} {ch['name']}")
                        st.caption(ch["name_en"])
                        if st.button("অধ্যায়ে যান →", key=f"ch_{ch['id']}", use_container_width=True):
                            st.session_state.current_chapter_id   = ch["id"]
                            st.session_state.current_chapter_name = ch["name"]
                            st.session_state.current_page = "chapter"
                            st.rerun()
 