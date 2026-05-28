import streamlit as st
from database.db_helpers import get_user_attempts, get_exam_instance
 
EXAM_LABELS = {
    "hsc_mcq":     "HSC MCQ পরীক্ষা",
    "hsc_written": "HSC রচনামূলক পরীক্ষা",
    "du_mcq":      "ঢাকা বিশ্ববিদ্যালয় MCQ",
    "du_written":  "ঢাকা বিশ্ববিদ্যালয় রচনামূলক",
    "buet_mcq":    "বুয়েট MCQ",
    "buet_written":"বুয়েট রচনামূলক",
}
 
def show_history():
    st.title("📝 পরীক্ষার ইতিহাস")
    st.divider()
 
    user_id  = st.session_state.user_id
    attempts = get_user_attempts(user_id)
    completed = [a for a in attempts if a["completed"] == 1]
 
    if not completed:
        st.info("এখনো কোনো পরীক্ষা সম্পন্ন হয়নি।")
        return
 
    for att in completed:
        label = EXAM_LABELS.get(att["exam_type"], att["exam_type"])
        score = att.get("score") or 0
        date  = att.get("completed_at", att["started_at"])[:10]
 
        if score >= 80:
            color = "#27ae60"
        elif score >= 60:
            color = "#f39c12"
        else:
            color = "#e74c3c"
 
        with st.expander(
            f"📋 {label} | {date} | "
            f"স্কোর: {score:.1f}%"
        ):
            st.markdown(f"**পরীক্ষার ধরন:** {label}")
            st.markdown(f"**তারিখ:** {date}")
            st.markdown(
                f'<span style="color:{color}; font-size:1.5em; font-weight:bold;">'
                f'স্কোর: {score:.1f}%</span>',
                unsafe_allow_html=True
            )
            if att.get("feedback"):
                with st.container():
                    st.markdown("**ফিডব্যাক:**")
                    st.markdown(att["feedback"])
 
            # Retake button
            if st.button(f"🔄 পুনরায় দিন (একই প্রশ্ন)", key=f"retake_{att['id']}"):
                st.session_state.selected_exam_type = att["exam_type"]
                st.session_state.current_page = "exam"
                st.rerun()