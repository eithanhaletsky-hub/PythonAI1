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

TITLE = "➗ שברים"
SUMMARY_TITLE = "סיכום – שברים"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/שבר_מתמטי
- https://he.wikipedia.org/wiki/שבר_מונפש
"""

QUESTIONS = [
    ("מהו שבר מונפש?", ["שבר שבו המונה גדול מהמכנה", "שבר עם מכנה 1", "שבר עם מונה שווה למכנה", "שבר שלילי"], 0),
    ("כמה הוא 1/2 + 1/3?", ["5/6", "2/5", "1/5", "3/6"], 0),
    ("איך הופכים שבר להפוך?", ["החלפת מונה ומכנה", "חיבור מונה למכנה", "כפילת מונה במכנה", "חיסור מונה מהמכנה"], 0),
    ("מהו מכנה משותף?", ["מכנה שמחלק את שני השברים", "המכנה הגדול ביותר", "המספר שנמצא מתחת לקו השבר", "המספר שמחלק את המונה"], 0),
    ("איך מפשטים שבר?", ["מחלקים מונה ומכנה באותו מספר", "מוסיפים למונה", "כופלים במכנה", "חוסרים מונה"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
שברים מאפשרים לייצג חלקים שלם מתוך יחידה שלמה.  
הם מבוססים על יחס בין מונה למכנה.

שברים שימושיים בחישובים רבים בחיי היום-יום, במתמטיקה ובמדעים.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_fractions")

if st.button("סיום החידון", key="submit_fractions"):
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
