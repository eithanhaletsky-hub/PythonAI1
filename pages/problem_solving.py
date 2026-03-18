import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="פתרון בעיות", layout="wide")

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

TITLE = "🧩 פתרון בעיות"
SUMMARY_TITLE = "סיכום – פתרון בעיות"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/פתרון_בעיות
- https://en.wikipedia.org/wiki/Problem_solving
"""

QUESTIONS = [
    ("מהו פתרון בעיות?", ["תהליך למציאת פתרון לאתגר או משימה", "הימנעות מבעיה", "תגובה רגשית", "העתקת פתרון"], 0),
    ("מהו שלב ראשון בפתרון בעיות?", ["הגדרת הבעיה", "התעלמות מהבעיה", "פתרון מידי", "שכחת הבעיה"], 0),
    ("מהי חשיבות הניתוח?", ["להבין את שורש הבעיה", "לקבל החלטות מהירות", "להזניח פרטים", "לקבל פתרון אקראי"], 0),
    ("מהי חשיבה יצירתית בפתרון בעיות?", ["מציאת פתרונות חדשים ולא שגרתיים", "שכפול פתרונות קיימים", "הימנעות מבעיה", "בחירת הפתרון הראשון"], 0),
    ("מהי דרך טובה להתגבר על בעיות מורכבות?", ["פירוק הבעיה לחלקים קטנים", "התעלמות מהבעיה", "להמתין שייעלם", "להאשים אחרים"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
פתרון בעיות הוא תהליך שבו מזהים את הבעיה, מנתחים אותה ומפתחים דרכים לטפל בה בצורה יעילה ויצירתית.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_problem")

if st.button("סיום החידון", key="submit_problem"):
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
