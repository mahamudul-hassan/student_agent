"""
Exam generation and evaluation module.
Uses dummy questions — replace with real RAG-based generation later.
"""
 
import json
import random
 
# ── Exam timing (seconds) ─────────────────────────────────────────────────────
EXAM_TIME = {
    "hsc_mcq":     35 * 60,   # 35 minutes
    "hsc_written": 180 * 60,  # 3 hours
    "du_mcq":      60 * 60,   # 1 hour
    "du_written":  120 * 60,  # 2 hours
    "buet_mcq":    60 * 60,   # 1 hour
    "buet_written":150 * 60,  # 2.5 hours
}
 
# ── Dummy question bank ────────────────────────────────────────────────────────
DUMMY_MCQ_QUESTIONS = [
    {
        "type": "mcq",
        "question": "নিউটনের দ্বিতীয় সূত্র অনুযায়ী, বলের সমীকরণ কোনটি?",
        "options": ["F = mv", "F = ma", "F = m/a", "F = a/m"],
        "correct": 1,
        "explanation": "নিউটনের দ্বিতীয় সূত্র: F = ma, যেখানে F বল, m ভর এবং a ত্বরণ।"
    },
    {
        "type": "mcq",
        "question": "মুক্তপতনের ত্বরণ g-এর মান কত?",
        "options": ["8.9 m/s²", "9.8 m/s²", "10.8 m/s²", "9.0 m/s²"],
        "correct": 1,
        "explanation": "পৃথিবীর পৃষ্ঠে মুক্তপতনের ত্বরণ g = 9.8 m/s² (প্রায় 10 m/s²)।"
    },
    {
        "type": "mcq",
        "question": "শক্তির SI একক কী?",
        "options": ["ওয়াট", "নিউটন", "জুল", "পাসকাল"],
        "correct": 2,
        "explanation": "শক্তির SI একক জুল (J)। 1 জুল = 1 নিউটন × 1 মিটার।"
    },
    {
        "type": "mcq",
        "question": "আলোর বায়ুতে বেগ কত?",
        "options": ["3×10⁶ m/s", "3×10⁸ m/s", "3×10¹⁰ m/s", "3×10⁴ m/s"],
        "correct": 1,
        "explanation": "আলোর বায়ুতে বেগ c = 3×10⁸ m/s।"
    },
    {
        "type": "mcq",
        "question": "সরল দোলকের দোলনকাল কোন সূত্রে পাওয়া যায়?",
        "options": ["T = 2π√(m/k)", "T = 2π√(L/g)", "T = 2π√(g/L)", "T = π√(L/g)"],
        "correct": 1,
        "explanation": "সরল দোলকের দোলনকাল: T = 2π√(L/g), যেখানে L দোলকের দৈর্ঘ্য এবং g মহাকর্ষীয় ত্বরণ।"
    },
    {
        "type": "mcq",
        "question": "স্নেলের সূত্র কোন ঘটনা ব্যাখ্যা করে?",
        "options": ["আলোর প্রতিফলন", "আলোর প্রতিসরণ", "আলোর বিচ্ছুরণ", "আলোর বিক্ষেপণ"],
        "correct": 1,
        "explanation": "স্নেলের সূত্র n₁sinθ₁ = n₂sinθ₂ আলোর প্রতিসরণ ব্যাখ্যা করে।"
    },
    {
        "type": "mcq",
        "question": "তাপগতিবিদ্যার প্রথম সূত্র কী?",
        "options": ["Q = ΔU + W", "ΔU = Q - W", "W = Q + ΔU", "ΔU = Q + W"],
        "correct": 1,
        "explanation": "তাপগতিবিদ্যার প্রথম সূত্র: ΔU = Q - W, যেখানে ΔU অভ্যন্তরীণ শক্তির পরিবর্তন।"
    },
    {
        "type": "mcq",
        "question": "ডপলার প্রভাবে উৎস কাছে আসলে কম্পাঙ্কের কী হয়?",
        "options": ["কমে", "বাড়ে", "একই থাকে", "শূন্য হয়"],
        "correct": 1,
        "explanation": "ডপলার প্রভাবে উৎস পর্যবেক্ষকের কাছে আসলে শব্দের আপাত কম্পাঙ্ক বাড়ে।"
    },
    {
        "type": "mcq",
        "question": "মহাকর্ষ ধ্রুবক G-এর মান কত?",
        "options": ["6.67×10⁻¹⁰ N·m²/kg²", "6.67×10⁻¹¹ N·m²/kg²", "6.67×10⁻¹² N·m²/kg²", "6.67×10⁻⁹ N·m²/kg²"],
        "correct": 1,
        "explanation": "মহাকর্ষ ধ্রুবক G = 6.67×10⁻¹¹ N·m²/kg²।"
    },
    {
        "type": "mcq",
        "question": "গতিশক্তির সূত্র কোনটি?",
        "options": ["KE = mv", "KE = ½mv²", "KE = mv²", "KE = 2mv²"],
        "correct": 1,
        "explanation": "গতিশক্তি KE = ½mv², যেখানে m ভর এবং v বেগ।"
    },
    {
        "type": "mcq",
        "question": "ইয়ং এর গুণাংকের একক কী?",
        "options": ["নিউটন", "জুল", "পাসকাল (N/m²)", "কিলোগ্রাম"],
        "correct": 2,
        "explanation": "ইয়ং এর গুণাংক Y = (F/A)/(ΔL/L), এর একক পাসকাল (Pa = N/m²)।"
    },
    {
        "type": "mcq",
        "question": "পালানোর বেগ (escape velocity) পৃথিবীর জন্য কত?",
        "options": ["7.9 km/s", "11.2 km/s", "9.8 km/s", "15.0 km/s"],
        "correct": 1,
        "explanation": "পৃথিবীর পালানোর বেগ ve = √(2gR) ≈ 11.2 km/s।"
    },
]
 
DUMMY_WRITTEN_QUESTIONS = [
    {
        "type": "written",
        "question": "নিউটনের গতিসূত্র তিনটি লিখুন এবং প্রতিটির একটি করে উদাহরণ দিন।",
        "marks": 5,
        "model_answer": """**নিউটনের তিনটি গতিসূত্র:**
 
**প্রথম সূত্র (জাড্যের সূত্র):**
বাহ্যিক বল প্রয়োগ না করলে স্থির বস্তু স্থিরই থাকে এবং গতিশীল বস্তু সমবেগে সরলরেখায় চলতে থাকে।
উদাহরণ: চলন্ত গাড়ি হঠাৎ থামলে যাত্রীরা সামনে ঝুঁকে পড়েন।
 
**দ্বিতীয় সূত্র (ভরবেগের পরিবর্তনের সূত্র):**
F = ma — বস্তুর ত্বরণ প্রযুক্ত নেট বলের সমানুপাতিক এবং ভরের ব্যস্তানুপাতিক।
উদাহরণ: ক্রিকেট বলে বেশি বল প্রয়োগ করলে বলটি বেশি দ্রুত যায়।
 
**তৃতীয় সূত্র (ক্রিয়া-প্রতিক্রিয়া সূত্র):**
প্রতিটি ক্রিয়ার একটি সমান ও বিপরীত প্রতিক্রিয়া আছে।
উদাহরণ: রকেট পেছনে গ্যাস নিক্ষেপ করে সামনে এগিয়ে যায়।"""
    },
    {
        "type": "written",
        "question": "সমত্বরণে গতির তিনটি সমীকরণ প্রতিপাদন করুন।",
        "marks": 6,
        "model_answer": """**সমত্বরণে গতির তিনটি সমীকরণ:**
 
ধরি, প্রাথমিক বেগ = u, চূড়ান্ত বেগ = v, ত্বরণ = a, সময় = t, সরণ = s
 
**প্রথম সমীকরণ: v = u + at**
ত্বরণের সংজ্ঞা থেকে: a = (v - u)/t
∴ v = u + at
 
**দ্বিতীয় সমীকরণ: s = ut + ½at²**
গড় বেগ = (u + v)/2 = (u + u + at)/2 = u + ½at
s = গড় বেগ × সময় = (u + ½at)t = ut + ½at²
 
**তৃতীয় সমীকরণ: v² = u² + 2as**
প্রথম সমীকরণ থেকে: t = (v - u)/a
দ্বিতীয় সমীকরণে বসিয়ে:
s = u(v-u)/a + ½a(v-u)²/a²
2as = 2u(v-u) + (v-u)² = (v-u)(2u + v - u) = (v-u)(v+u) = v² - u²
∴ v² = u² + 2as"""
    },
    {
        "type": "written",
        "question": "শক্তির সংরক্ষণ নীতি ব্যাখ্যা করুন। মুক্তপতনশীল বস্তুর ক্ষেত্রে এটি প্রমাণ করুন।",
        "marks": 5,
        "model_answer": """**শক্তির সংরক্ষণ নীতি:**
শক্তি সৃষ্টি বা ধ্বংস হয় না, কেবল এক রূপ থেকে অন্য রূপে রূপান্তরিত হয়।
মোট যান্ত্রিক শক্তি = গতিশক্তি + স্থিতিশক্তি = ধ্রুবক।
 
**মুক্তপতনে প্রমাণ:**
ধরি উচ্চতা h থেকে m ভরের বস্তু ছেড়ে দেওয়া হলো।
 
শুরুতে (বিরামে):
- গতিশক্তি KE = 0 (v = 0)
- স্থিতিশক্তি PE = mgh
- মোট শক্তি = mgh
 
মাঝপথে (উচ্চতা h/2):
- v² = 2g(h/2) = gh → v = √(gh)
- KE = ½mv² = ½m(gh) = mgh/2
- PE = mg(h/2) = mgh/2
- মোট শক্তি = mgh/2 + mgh/2 = mgh ✓
 
ভূমিতে পৌঁছানোর আগে (h = 0):
- v² = 2gh → v = √(2gh)
- KE = ½m(2gh) = mgh
- PE = 0
- মোট শক্তি = mgh ✓
 
সুতরাং মোট যান্ত্রিক শক্তি সর্বদা mgh = ধ্রুবক।"""
    },
]
 
def generate_exam_questions(exam_type: str, chapter_id: int = None) -> list:
    """
    Generate questions for an exam.
    Currently returns shuffled dummy questions.
    TODO: Replace with real RAG-based generation.
    """
    if "mcq" in exam_type:
        questions = random.sample(DUMMY_MCQ_QUESTIONS, min(10, len(DUMMY_MCQ_QUESTIONS)))
        return questions
    else:
        questions = random.sample(DUMMY_WRITTEN_QUESTIONS, min(3, len(DUMMY_WRITTEN_QUESTIONS)))
        return questions
 
def get_exam_time(exam_type: str) -> int:
    """Return exam duration in seconds."""
    return EXAM_TIME.get(exam_type, 60 * 60)
 
def evaluate_mcq(questions: list, answers: dict) -> tuple[float, str]:
    """
    Evaluate MCQ answers.
    Returns (score_percent, feedback_text).
    """
    correct = 0
    total = len(questions)
    feedback_lines = []
 
    for i, q in enumerate(questions):
        user_ans = answers.get(str(i), -1)
        is_correct = (user_ans == q["correct"])
        if is_correct:
            correct += 1
        status = "✅" if is_correct else "❌"
        feedback_lines.append(
            f"{status} **প্রশ্ন {i+1}:** {q['question']}\n"
            f"   আপনার উত্তর: **{q['options'][user_ans] if user_ans >= 0 else 'উত্তর দেননি'}** | "
            f"সঠিক উত্তর: **{q['options'][q['correct']]}**\n"
            f"   📖 {q['explanation']}\n"
        )
 
    score = (correct / total * 100) if total > 0 else 0
    feedback = f"**মোট স্কোর: {correct}/{total} ({score:.1f}%)**\n\n---\n\n" + "\n".join(feedback_lines)
    return score, feedback
 
def evaluate_written(questions: list, answers: dict) -> tuple[float, str]:
    """
    Evaluate written answers (shows model answer, basic rubric).
    Returns (score_percent, feedback_text).
    """
    feedback_lines = []
    total_marks = sum(q.get("marks", 5) for q in questions)
    earned = 0
 
    for i, q in enumerate(questions):
        user_ans = answers.get(str(i), "").strip()
        marks = q.get("marks", 5)
 
        # Simple length-based scoring (replace with real LLM eval later)
        if len(user_ans) > 200:
            q_score = marks * 0.8
        elif len(user_ans) > 80:
            q_score = marks * 0.5
        elif len(user_ans) > 20:
            q_score = marks * 0.3
        else:
            q_score = 0
 
        earned += q_score
 
        feedback_lines.append(
            f"### প্রশ্ন {i+1} ({marks} নম্বর)\n"
            f"**প্রশ্ন:** {q['question']}\n\n"
            f"**আপনার উত্তর:**\n{user_ans if user_ans else '*(কোনো উত্তর দেওয়া হয়নি)*'}\n\n"
            f"**আদর্শ উত্তর:**\n{q['model_answer']}\n\n"
            f"**প্রাপ্ত নম্বর:** {q_score:.1f}/{marks}\n\n---\n"
        )
 
    score = (earned / total_marks * 100) if total_marks > 0 else 0
    summary = f"**মোট: {earned:.1f}/{total_marks} ({score:.1f}%)**\n\n"
    feedback = summary + "\n".join(feedback_lines)
    return score, feedback