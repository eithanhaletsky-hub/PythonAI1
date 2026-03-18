import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="ניהול זמן", layout="wide")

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

TITLE = "⏰ ניהול זמן"
SUMMARY_TITLE = "סיכום – ניהול זמן"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/ניהול_זמן
- https://en.wikipedia.org/wiki/Time_management
"""

QUESTIONS = [
    ("מהו ניהול זמן?", ["תכנון ושליטה בשימוש בזמן", "הזנחת משימות", "הימנעות מעבודה", "עבודה ללא הפסקות"], 0),
    ("מהי שיטת פומודורו?", ["טכניקת עבודה עם זמני הפסקה קבועים", "שיטה לניהול כסף", "שיטה ללמידה קבוצתית", "טכניקת מדיטציה"], 0),
    ("איך ניתן להגדיל יעילות בעבודה?", ["תכנון מראש וקביעת עדיפויות", "לעבוד ללא הפסקות", "לבטל משימות קשות", "לדחות משימות"], 0),
    ("מהי חשיבות ההפסקות בעבודה?", ["מנוחה משפרת ריכוז ויעילות", "הפסקות מבזבזות זמן", "הפסקות גורמות לעצלות", "הפסקות מונעות סיום"], 0),
    ("מהי מטרת ניהול זמן טוב?", ["להשיג מטרות בצורה יעילה ומאורגנת", "לעבוד כל הזמן", "להתעצל", "להזניח משימות"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
ניהול זמן הוא תהליך של תכנון ושליטה בזמן כדי להגדיל יעילות ולהשיג מטרות בצורה מאורגנת.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_time")

if st.button("סיום החידון", key="submit_time"):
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
