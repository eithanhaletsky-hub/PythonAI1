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

TITLE = "🐍 תכנות – פייתון"
SUMMARY_TITLE = "סיכום – פייתון"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/Python
- https://he.wikipedia.org/wiki/שפת_תכנות_פייתון
- https://docs.python.org/3/tutorial/
"""

QUESTIONS = [
    ("איך מגדירים משתנה בפייתון?", ["x = 5", "var x = 5", "int x = 5", "define x = 5"], 0),
    ("מה תפקיד הפונקציה print()?", ["הדפסת טקסט למסך", "קריאת קלט", "שמירת קובץ", "מחיקת משתנה"], 0),
    ("כיצד כותבים לולאת for בפייתון?", ["for i in range(5):", "for (i=0; i<5; i++)", "loop i from 1 to 5", "while i < 5:"], 0),
    ("מהו סוג הנתונים של True ו-False?", ["Boolean", "Integer", "String", "Float"], 0),
    ("כיצד מגדירים פונקציה בפייתון?", ["def my_func():", "function my_func()", "func my_func()", "define my_func()"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
פייתון היא שפת תכנות פופולרית, פשוטה לקריאה ולמידה, ומתאימה למגוון רחב של יישומים – ממדע נתונים ועד פיתוח אתרים.  
היא כוללת תחביר ברור, תמיכה במודולים וספריות רבות.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_python_programming")

if st.button("סיום החידון", key="submit_python_programming"):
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
