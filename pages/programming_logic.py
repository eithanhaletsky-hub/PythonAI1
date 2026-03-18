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

TITLE = "🔍 תכנות – לוגיקה"
SUMMARY_TITLE = "סיכום – תכנות לוגי"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/לוגיקה_מתמטית
- https://he.wikipedia.org/wiki/תכנות_מחשב#לוגיקה
- https://he.wikipedia.org/wiki/תנאי_בקרה
"""

QUESTIONS = [
    ("מהי לוגיקה בתכנות?", ["תכנון רצף פעולות", "קוד אקראי", "משתנה", "פונקציה"], 0),
    ("מהו תנאי IF?", ["בדיקה שמבצעת פעולה על פי תנאי", "לולאה אינסופית", "הגדרת פונקציה", "הצהרת משתנה"], 0),
    ("מה עושה לולאת WHILE?", ["מבצעת פעולה כל עוד תנאי נכון", "מבצעת פעולה פעם אחת", "מגדירה משתנה", "מסיימת תוכנית"], 0),
    ("מהו AND בלוגיקה?", ["פעולת חיבור בין שני תנאים", "הפסקת קוד", "לולאה מיוחדת", "משתנה"], 0),
    ("מהו ELSE?", ["פעולה המבוצעת כשתנאי IF לא מתקיים", "לולאה", "משתנה", "פונקציה"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
תכנות לוגי מתמקד בבניית תנאים, לולאות והחלטות המבוססות על לוגיקה מתמטית.  
מטרתו להבטיח שהתוכנית תפעל כראוי במצבים שונים.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_logic_programming")

if st.button("סיום החידון", key="submit_logic_programming"):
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
