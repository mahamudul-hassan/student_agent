"""
Note generation module.
Processes chat history and creates structured Bangla academic notes.
"""
 
from database.db_helpers import get_messages, save_note
from datetime import datetime
 
def generate_note_from_chat(chat_id: int, user_id: int, chapter_id: int, chapter_name: str) -> dict:
    """
    Generate a structured academic note from all messages in a chat.
    Returns a dict with title and content.
    """
    messages = get_messages(chat_id)
    if not messages:
        return None
 
    # Build note content
    lines = []
    lines.append(f"# {chapter_name} — অধ্যয়ন নোট")
    lines.append(f"**তৈরির তারিখ:** {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## প্রশ্ন ও উত্তর সারসংক্ষেপ")
    lines.append("")
 
    q_num = 1
    i = 0
    while i < len(messages):
        msg = messages[i]
        if msg["role"] == "user":
            lines.append(f"### প্রশ্ন {q_num}: {msg['content']}")
            lines.append("")
            # Find the next assistant message
            if i + 1 < len(messages) and messages[i + 1]["role"] == "assistant":
                answer = messages[i + 1]["content"]
                # Clean markdown markers for plain note
                answer_clean = answer.replace("**", "").replace("# ", "").replace("## ", "")
                lines.append(f"**উত্তর:**")
                lines.append(answer_clean)
                lines.append("")
                i += 2
            else:
                i += 1
            q_num += 1
        else:
            i += 1
 
    lines.append("---")
    lines.append("*এই নোটটি Physics First Paper AI সিস্টেম দ্বারা স্বয়ংক্রিয়ভাবে তৈরি করা হয়েছে।*")
 
    title   = f"{chapter_name} — নোট ({datetime.now().strftime('%d/%m/%Y')})"
    content = "\n".join(lines)
 
    note_id = save_note(user_id, chat_id, chapter_id, title, content)
    return {"id": note_id, "title": title, "content": content}