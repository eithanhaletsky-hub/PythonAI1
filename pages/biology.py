import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="ביולוגיה", layout="wide")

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

TITLE = "🧬 ביולוגיה"
SUMMARY_TITLE = "סיכום – ביולוגיה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/ביולוגיה
- https://he.wikipedia.org/wiki/תא
- https://he.wikipedia.org/wiki/גנטיקה
"""

QUESTIONS = [
    ("מהו תא?", ["יחידת המבנה והפונקציה הבסיסית של החיים", "חומר כימי", "אורגניזם שלם", "אברון בתוך התא"], 0),
    ("מהי גנטיקה?", ["חקר התורשה והגנים", "חקר החומרים הכימיים", "חקר הכוכבים", "חקר הטבע"], 0),
    ("מהו DNA?", ["חומר גנטי בתאים", "חלבון", "ויטמין", "אנזים"], 0),
    ("מהו אורגניזם?", ["יצור חי שלם", "חלקיק כימי", "מערכת אקולוגית", "מיקרואורגניזם"], 0),
    ("מהי מערכת עיכול?", ["מערכת המפרקת מזון בגוף", "מערכת הנשימה", "מערכת העצבים", "מערכת הלב"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
ביולוגיה היא המדע החוקר את החיים, את המבנה, הפונקציות, התהליכים והתורשה של אורגניזמים חיים.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_biology")

if st.button("סיום החידון", key="submit_biology"):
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
