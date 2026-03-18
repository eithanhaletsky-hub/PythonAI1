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

TITLE = "∫ חשבון אינטגרלי"
SUMMARY_TITLE = "סיכום – חשבון אינטגרלי"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/חשבון_אינטגרלי
- https://he.wikipedia.org/wiki/אינטגרל
- https://en.wikipedia.org/wiki/Integral_calculus
"""

QUESTIONS = [
    ("מהו אינטגרל?", ["פעולת מציאת שטח מתחת לגרף", "נגזרת", "סכום של מספרים", "סדרה מתמטית"], 0),
    ("מהי נגזרת?", ["שיעור השינוי של פונקציה", "אינטגרל", "מספר קבוע", "משוואה"], 0),
    ("מה משמעות האינטגרל הלא מוגדר?", ["אוסף כל האינטגרלים עם קבוע", "שטח מוגדר", "מספר שלם", "ערך מינימלי"], 0),
    ("מה הסימן של אינטגרל?", ["∫", "∆", "Σ", "∂"], 0),
    ("מה עושה אינטגרל מוגדר?", ["מחושב שטח בין קווים בתחום מסוים", "מחושב ערך ממוצע", "מחושב גודל זווית", "מחושב סכום סדרה"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
חשבון אינטגרלי הוא ענף במתמטיקה העוסק בחישוב שטחים מתחת לעקומות, הפוך לנגזרות, ומשמש בכלכלה, פיזיקה והנדסה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_calculus_integral")

if st.button("סיום החידון", key="submit_calculus_integral"):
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
