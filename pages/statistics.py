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

TITLE = "📊 סטטיסטיקה"
SUMMARY_TITLE = "סיכום – סטטיסטיקה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/סטטיסטיקה
- https://he.wikipedia.org/wiki/ממוצע
- https://he.wikipedia.org/wiki/מדד_שונות
"""

QUESTIONS = [
    ("מהו ממוצע?", ["סכום הערכים חלקי מספרם", "הערך האמצעי", "הערך הנפוץ ביותר", "פער בין ערכים"], 0),
    ("מהו מדד השונות?", ["מדד לפיזור הנתונים סביב הממוצע", "הערך הגבוה ביותר", "מספר הנתונים", "הערך הנמוך ביותר"], 0),
    ("מהו מדד החציון?", ["הערך האמצעי בסדרה ממוינת", "ממוצע הערכים", "מספר הנתונים", "הערך הנפוץ ביותר"], 0),
    ("מהו סטיית תקן?", ["שורש ריבועי של השונות", "הפרש בין הערכים", "הערך הגבוה ביותר", "כמות הנתונים"], 0),
    ("מה המטרה של סטטיסטיקה?", ["לנתח ולהבין נתונים", "לחשב משוואות", "למצוא זוויות", "לצייר גרפים"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
סטטיסטיקה היא תחום במתמטיקה שעוסק באיסוף, ניתוח, והסקת מסקנות מנתונים.  
היא כוללת מדדים מרכזיים כמו ממוצע, חציון, שונות וסטיית תקן.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_statistics")

if st.button("סיום החידון", key="submit_statistics"):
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
