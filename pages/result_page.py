import streamlit as st
 
EXAM_LABELS = {
    "hsc_mcq":     "HSC MCQ পরীক্ষা",
    "hsc_written": "HSC রচনামূলক পরীক্ষা",
    "du_mcq":      "ঢাকা বিশ্ববিদ্যালয় MCQ",
    "du_written":  "ঢাকা বিশ্ববিদ্যালয় রচনামূলক",
    "buet_mcq":    "বুয়েট MCQ",
    "buet_written":"বুয়েট রচনামূলক",
}
 
def show_result():
    score     = st.session_state.get("result_score", 0)
    feedback  = st.session_state.get("result_feedback", "কোনো ফিডব্যাক নেই।")
    exam_type = st.session_state.get("result_exam_type", "")
    label     = EXAM_LABELS.get(exam_type, exam_type)
 
    st.title(f"📊 পরীক্ষার ফলাফল — {label}")
    st.divider()
 
    # Score badge
    if score >= 80:
        grade = "🥇 অসাধারণ!"
        color = "#27ae60"
    elif score >= 60:
        grade = "🥈 ভালো"
        color = "#f39c12"
    elif score >= 40:
        grade = "🥉 মোটামুটি"
        color = "#e67e22"
    else:
        grade = "📚 আরও পড়ুন"
        color = "#e74c3c"
 
    st.markdown(
        f'<div style="background:#1a1a2e; border:2px solid {color}; border-radius:12px; '
        f'padding:20px; text-align:center; margin-bottom:20px;">'
        f'<h2 style="color:{color};">{grade}</h2>'
        f'<h1 style="color:{color}; font-size:3em;">{score:.1f}%</h1>'
        f'</div>',
        unsafe_allow_html=True
    )
 
    st.subheader("📋 বিস্তারিত ফিডব্যাক")
    st.markdown(feedback)
 
    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🏠 হোমে যান", use_container_width=True):
            st.session_state.current_page = "home"
            st.rerun()
    with col2:
        if st.button("📝 পরীক্ষার ইতিহাস", use_container_width=True):
            st.session_state.current_page = "history"
            st.rerun()
    with col3:
        if st.session_state.current_chapter_id:
            if st.button("📖 অধ্যায়ে ফিরুন", use_container_width=True):
                st.session_state.current_page = "chapter"
                st.rerun()
 