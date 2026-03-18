import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(layout="wide")

st.markdown("""
<style>
.page-box{
    background:#f5f5f5;
    padding:20px;
    border-radius:10px;
}
.quiz-box{
    background:#ffffff;
    padding:20px;
    border-radius:10px;
    border:1px solid #ddd;
}
</style>
""", unsafe_allow_html=True)

TITLE = "📏 טריגונומטריה"
SUMMARY_TITLE = "סיכום – טריגונומטריה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/טריגונומטריה
- https://he.wikipedia.org/wiki/סינוס
- https://he.wikipedia.org/wiki/קוסינוס
"""

QUESTIONS = [
    ("מהו סינוס של זווית?", ["יחס בין הניצב מול לזווית והיתר", "זווית במשולש", "אורך הצלע הקטנה", "היקף המעגל"], 0),
    ("מהו קוסינוס של זווית?", ["יחס בין הניצב הסמוך לזווית והיתר", "אורך הצלע הגדולה", "זווית ישרה", "יחס בין היתר לניצב"], 0),
    ("מהו טנגנס?", ["יחס בין סינוס לקוסינוס", "זווית במשולש", "מרחק בין שתי נקודות", "אורך קוטר המעגל"], 0),
    ("כמה זוויות יש במשולש ישר זווית?", ["3", "4", "2", "1"], 0),
    ("מהו היתר במשולש ישר זווית?", ["הצלע הארוכה ביותר", "הצלע הקטנה ביותר", "זווית ישרה", "מרחק בין זוויות"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
טריגונומטריה עוסקת בקשרים בין זוויות וצלעות במשולשים, ומשתמשת בפונקציות כמו סינוס, קוסינוס וטנגנס לחישובים במתמטיקה והנדסה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_trigonometry")

if st.button("סיום החידון", key="submit_trigonometry"):
    score = sum(
        1 for i, (_, opts, c) in enumerate(QUESTIONS)
        if answers[i] and opts.index(answers[i]) == c
    )
    users = load_users()
    s = users[st.session_state.username]["stats"]
    s["xp"] += score * 10
    s["quizzes_completed"] += 1
    s["correct_total"] += score
    s["questions_total"] += len(QUESTIONS)
    save_users(users)

    st.success(f"תוצאה: {score}/{len(QUESTIONS)}")

st.markdown('</div>', unsafe_allow_html=True)

st.subheader("מקורות להעמקה")
st.write(WIKI_LINKS)
