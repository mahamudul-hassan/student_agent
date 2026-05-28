# Complete list of HSC Physics 1st Paper chapters
CHAPTERS = [
    {"id": 1,  "name": "ভৌত জগৎ ও পরিমাপ",           "name_en": "Physical World & Measurement",    "icon": "📏"},
    {"id": 2,  "name": "ভেক্টর",                       "name_en": "Vectors",                          "icon": "➡️"},
    {"id": 3,  "name": "গতিবিদ্যা",                    "name_en": "Kinematics",                       "icon": "🏃"},
    {"id": 4,  "name": "নিউটনের গতিসূত্র ও মহাকর্ষ",  "name_en": "Newton's Laws & Gravitation",      "icon": "🍎"},
    {"id": 5,  "name": "কাজ, শক্তি ও ক্ষমতা",          "name_en": "Work, Energy & Power",             "icon": "⚡"},
    {"id": 6,  "name": "মহাকর্ষ",                       "name_en": "Gravitation",                      "icon": "🌍"},
    {"id": 7,  "name": "পদার্থের গুণাগুণ",              "name_en": "Properties of Matter",            "icon": "🔬"},
    {"id": 8,  "name": "পর্যায়বৃত্ত গতি",              "name_en": "Periodic Motion",                  "icon": "🌀"},
    {"id": 9,  "name": "তরঙ্গ ও শব্দ",                  "name_en": "Waves & Sound",                    "icon": "🔊"},
    {"id": 10, "name": "আলো",                           "name_en": "Light (Optics)",                   "icon": "💡"},
    {"id": 11, "name": "তাপগতিবিদ্যা",                  "name_en": "Thermodynamics",                   "icon": "🌡️"},
]
 
def get_chapter_by_id(chapter_id):
    for ch in CHAPTERS:
        if ch["id"] == chapter_id:
            return ch
    return None