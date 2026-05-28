"""
Knowledge base scanner.
Scans the knowledge_base folder and tracks PDFs.
Ready for real vector DB integration.
"""
 
import os
from database.db_helpers import get_connection
 
KB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "knowledge_base")
 
FOLDERS = {
    "physics_books": "পদার্থবিজ্ঞান পাঠ্যপুস্তক",
    "hsc_mcq":       "HSC MCQ প্রশ্নপত্র",
    "hsc_written":   "HSC রচনামূলক প্রশ্নপত্র",
    "du_mcq":        "ঢাকা বিশ্ববিদ্যালয় MCQ",
    "du_written":    "ঢাকা বিশ্ববিদ্যালয় রচনামূলক",
    "buet_mcq":      "বুয়েট MCQ",
    "buet_written":  "বুয়েট রচনামূলক",
}
 
def scan_knowledge_base() -> dict:
    """
    Scan all knowledge base folders and return status.
    Returns dict: folder_name -> list of pdf filenames.
    """
    result = {}
    for folder, label in FOLDERS.items():
        folder_path = os.path.join(KB_PATH, folder)
        os.makedirs(folder_path, exist_ok=True)
        pdfs = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]
        result[folder] = {"label": label, "files": pdfs, "count": len(pdfs)}
    return result
 
def get_kb_summary() -> str:
    """Return a human-readable summary of KB status."""
    kb = scan_knowledge_base()
    lines = ["**জ্ঞানভাণ্ডার অবস্থা:**\n"]
    total = 0
    for folder, info in kb.items():
        count = info["count"]
        total += count
        status = "✅" if count > 0 else "⚠️ খালি"
        lines.append(f"{status} **{info['label']}**: {count} টি ফাইল")
    lines.append(f"\n**মোট:** {total} টি PDF ফাইল")
    return "\n".join(lines)