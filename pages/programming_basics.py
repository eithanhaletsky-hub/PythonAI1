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

TITLE = "💻 תכנות – בסיסי"
SUMMARY_TITLE = "סיכום – תכנות בסיסי"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/תכנות_מחשב
- https://he.wikipedia.org/wiki/שפת_תכנות
- https://he.wikipedia.org/wiki/אלגוריתם
"""

QUESTIONS = [
    ("מהו משתנה בתכנות?", ["כתובת זיכרון", "ערך שנשמר לזמן ריצה", "סוג נתונים", "פונקציה"], 1),
    ("מה זה לולאה?", ["מבנה לביצוע פעולה פעם אחת", "מבנה לחזרה על פעולה", "תנאי החלטה", "הגדרת פונקציה"], 1),
    ("מהי פונקציה?", ["חלק בקוד שניתן לקרוא לו", "סוג של משתנה", "לולאה מיוחדת", "מערך"], 0),
    ("מהו תנאי בתכנות?", ["בדיקה שמחזירה אמת או שקר", "לולאה", "משתנה", "ערך קבוע"], 0),
    ("מהו קוד מקור?", ["קוד כתוב בשפת תכנות לפני הריצה", "קוד במחשב אחרי הריצה", "קוד לא קריא", "פלט של תוכנה"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
תכנות בסיסי עוסק במושגים הראשוניים של יצירת תוכנות מחשב, הכוללים משתנים, לולאות, פונקציות ותנאים.  
הבנת היסודות מאפשרת פיתוח אלגוריתמים פשוטים ויישום לוגיקה בתוכניות.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_basic_programming")

if st.button("סיום החידון", key="submit_basic_programming"):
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
