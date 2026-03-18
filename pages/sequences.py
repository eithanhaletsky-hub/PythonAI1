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

TITLE = "➰ סדרות"
SUMMARY_TITLE = "סיכום – סדרות מתמטיות"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/סדרה_מתמטית
- https://he.wikipedia.org/wiki/טור_(מתמטיקה)
- https://he.wikipedia.org/wiki/סדרת_פיבונאצ׳י
"""

QUESTIONS = [
    ("מהי סדרה מתמטית?", ["רצף של מספרים לפי חוק מסוים", "מספר בודד", "משוואה עם משתנה", "זווית במשולש"], 0),
    ("מהי סדרת פיבונאצ'י?", ["סדרה שבה כל איבר הוא סכום שני האיברים הקודמים", "סדרה של מספרים זוגיים", "סדרה יורדת", "סדרה עם מספרים ראשוניים בלבד"], 0),
    ("מהו טור מתמטי?", ["סכום של איברי סדרה", "איבר בסדרה", "מספר ראשוני", "זווית"], 0),
    ("כיצד נקבע האיבר ה-n בסדרה חשבונית?", ["a₁ + (n-1)d", "a₁ × n", "a₁ / n", "a₁ - n"], 0),
    ("מהו הפרש בסדרה חשבונית?", ["ההפרש הקבוע בין שני איברים עוקבים", "האיבר הראשון בסדרה", "מספר האיברים", "סכום האיברים"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
סדרות הן רצפים של מספרים שמאורגנים לפי חוק מסוים.  
סדרות הן בסיס לניתוחים מתמטיים ויישומים בהנדסה, פיזיקה וכלכלה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_sequences")

if st.button("סיום החידון", key="submit_sequences"):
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
