import streamlit as st
import time
from streamlit_autorefresh import st_autorefresh
from modules.exams import generate_exam_questions, get_exam_time, evaluate_mcq, evaluate_written
from database.db_helpers import (
    create_exam_instance, get_exam_instance,
    create_attempt, save_attempt_answers, complete_attempt,
    get_user_attempts,
)
 
EXAM_LABELS = {
    "hsc_mcq":     "HSC MCQ পরীক্ষা",
    "hsc_written": "HSC রচনামূলক পরীক্ষা",
    "du_mcq":      "ঢাকা বিশ্ববিদ্যালয় MCQ",
    "du_written":  "ঢাকা বিশ্ববিদ্যালয় রচনামূলক",
    "buet_mcq":    "বুয়েট MCQ",
    "buet_written":"বুয়েট রচনামূলক",
}
 
def show_exam():
    # ── Auto-refresh every 1 second to update the timer ──────────────────────
    # Returns the number of times the page has refreshed (we don't use it)
    st_autorefresh(interval=1000, limit=None, key="exam_timer_refresh")
 
    exam_type = st.session_state.get("selected_exam_type", "hsc_mcq")
    ch_id     = st.session_state.current_chapter_id
    user_id   = st.session_state.user_id
    label     = EXAM_LABELS.get(exam_type, exam_type)
 
    st.title(f"📋 {label}")
    st.divider()
 
    # ── Load or create exam instance ─────────────────────────────────────────
    if "active_exam_instance_id" not in st.session_state or \
       st.session_state.get("active_exam_type") != exam_type:
 
        attempts  = get_user_attempts(user_id)
        completed = [a for a in attempts if a["exam_type"] == exam_type and a["completed"] == 1]
 
        if completed:
            # IMMUTABILITY: reuse the exact same exam instance
            instance_id = completed[0]["exam_instance_id"]
            st.info("♻️ পূর্ববর্তী পরীক্ষা পুনরায় লোড হচ্ছে (একই প্রশ্ন)।")
        else:
            # First attempt: generate a new exam instance
            questions   = generate_exam_questions(exam_type, ch_id)
            time_secs   = get_exam_time(exam_type)
            instance_id = create_exam_instance(exam_type, ch_id, questions, time_secs)
 
        attempt_id = create_attempt(user_id, instance_id)
        st.session_state.active_exam_instance_id = instance_id
        st.session_state.active_attempt_id       = attempt_id
        st.session_state.active_exam_type        = exam_type
        st.session_state.exam_start_time         = time.time()
        st.session_state.exam_answers            = {}
 
    instance_id = st.session_state.active_exam_instance_id
    attempt_id  = st.session_state.active_attempt_id
    instance    = get_exam_instance(instance_id)
    questions   = instance["questions"]
    time_secs   = instance["time_seconds"]
 
    # ── Calculate remaining time ──────────────────────────────────────────────
    elapsed   = time.time() - (st.session_state.exam_start_time or time.time())
    remaining = max(0, time_secs - int(elapsed))
    mins, secs = divmod(remaining, 60)
    hours, mins = divmod(mins, 60)
 
    if hours > 0:
        timer_str = f"{hours:02d}:{mins:02d}:{secs:02d}"
    else:
        timer_str = f"{mins:02d}:{secs:02d}"
 
    # Red when under 5 minutes, green otherwise
    color = "#e74c3c" if remaining < 300 else "#27ae60"
 
    st.markdown(
        f'<div style="background:#1a1a2e; border:2px solid {color}; border-radius:10px; '
        f'padding:10px 20px; text-align:center; font-size:32px; font-weight:bold; '
        f'color:{color}; font-family:monospace; margin-bottom:16px;">⏱ {timer_str}</div>',
        unsafe_allow_html=True
    )
 
    # ── Auto-submit when time runs out ────────────────────────────────────────
    if remaining == 0:
        st.error("⏰ সময় শেষ! স্বয়ংক্রিয়ভাবে জমা হচ্ছে...")
        _submit_exam(attempt_id, questions, exam_type)
        return
 
    # ── Question form ─────────────────────────────────────────────────────────
    is_mcq = "mcq" in exam_type
 
    with st.form("exam_form"):
        for i, q in enumerate(questions):
            st.markdown(f"---\n**প্রশ্ন {i+1}:** {q['question']}")
 
            if is_mcq:
                options = q["options"]
                choice  = st.radio(
                    "উত্তর নির্বাচন করুন:",
                    options=options,
                    index=None,
                    key=f"q_{i}",
                    label_visibility="collapsed",
                )
                if choice:
                    st.session_state.exam_answers[str(i)] = options.index(choice)
            else:
                marks = q.get("marks", 5)
                st.caption(f"নম্বর: {marks}")
                ans = st.text_area(
                    "আপনার উত্তর লিখুন:",
                    key=f"q_written_{i}",
                    height=150,
                )
                if ans:
                    st.session_state.exam_answers[str(i)] = ans
 
        submitted = st.form_submit_button(
            "✅ পরীক্ষা জমা দিন", type="primary", use_container_width=True
        )
        if submitted:
            _submit_exam(attempt_id, questions, exam_type)
 
 
def _submit_exam(attempt_id, questions, exam_type):
    """Evaluate and save the completed exam, then go to result page."""
    answers = st.session_state.exam_answers
    save_attempt_answers(attempt_id, answers)
 
    is_mcq = "mcq" in exam_type
    if is_mcq:
        score, feedback = evaluate_mcq(questions, answers)
    else:
        score, feedback = evaluate_written(questions, answers)
 
    complete_attempt(attempt_id, score, feedback)
 
    # Pass result to result page via session state
    st.session_state.result_attempt_id = attempt_id
    st.session_state.result_score      = score
    st.session_state.result_feedback   = feedback
    st.session_state.result_exam_type  = exam_type
 
    # Clean up exam session keys
    for key in [
        "active_exam_instance_id", "active_attempt_id", "active_exam_type",
        "exam_start_time", "exam_answers", "selected_exam_type",
    ]:
        st.session_state.pop(key, None)
 
    st.session_state.current_page = "result"
    st.rerun()