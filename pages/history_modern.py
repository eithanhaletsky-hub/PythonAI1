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

TITLE = "🌍 היסטוריה מודרנית"
SUMMARY_TITLE = "סיכום – היסטוריה מודרנית"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/היסטוריה_מודרנית
- https://he.wikipedia.org/wiki/מהפכה_תעשייתית
- https://he.wikipedia.org/wiki/מלחמת_העולם_השנייה
- https://he.wikipedia.org/wiki/טכנולוגיה
"""

QUESTIONS = [
    ("מה הייתה המהפכה התעשייתית?", ["שינוי במערכות ייצור", "סוג של מלחמה", "תנועה פוליטית", "אירוע ספורט"], 0),
    ("איזו מלחמה נקראת 'מלחמת העולם השנייה'?", ["המלחמה הגדולה בשנים 1939-1945", "מלחמת האזרחים בארה\"ב", "המלחמה הקרה", "מלחמת העולם הראשונה"], 0),
    ("איזה תחום התפתח מאוד בהיסטוריה המודרנית?", ["טכנולוגיה", "חקלאות", "פיאודליזם", "מיתולוגיה"], 0),
    ("מה הייתה חשיבות הטכנולוגיה בהיסטוריה המודרנית?", ["הפשטה של החיים והייצור", "העלאת מיסים", "הקמת טירות", "תנועות דתיות"], 0),
    ("איזה מהפכה הייתה מהפכה חברתית משמעותית?", ["מהפכת 1789 בצרפת", "המהפכה החקלאית", "המהפכה התעשייתית", "המהפכה הדיגיטלית"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
ההיסטוריה המודרנית כוללת תהליכים מרכזיים כמו המהפכה התעשייתית, מלחמות העולם, ופיתוח הטכנולוגיה שהשפיעו על העולם המודרני.
התקופה מתאפיינת בשינויים חברתיים, פוליטיים וכלכליים עמוקים.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_modern_history")

if st.button("סיום החידון", key="submit_modern_history"):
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
