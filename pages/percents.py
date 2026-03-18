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

TITLE = "📊 אחוזים"
SUMMARY_TITLE = "סיכום – אחוזים"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/אחוז
- https://he.wikipedia.org/wiki/חישוב_אחוזים
"""

QUESTIONS = [
    ("כמה הוא 20% מ-50?", ["5", "10", "15", "20"], 1),
    ("מהו אחוז שלם?", ["מספר מחולק ב-100", "חלק מתוך 100", "מספר גדול מ-100", "חלק קטן מ-1"], 1),
    ("איך להמיר אחוז לשבר עשרוני?", ["לחלק ב-100", "להכפיל ב-100", "לחסר 100", "להוסיף 100"], 0),
    ("מהו 50% בשבר?", ["1/2", "1/3", "1/4", "1/5"], 0),
    ("אם מחיר עלה מ-100 ל-120, מה אחוז העלייה?", ["10%", "15%", "20%", "25%"], 2),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
אחוזים הם דרך לייצג חלקים מתוך 100.  
השימוש בהם נפוץ בחישובים כלכליים, סטטיסטיקה, ומדידה.

הבנת אחוזים עוזרת לבצע חישובים מדויקים ולנתח נתונים בצורה פשוטה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_percentages")

if st.button("סיום החידון", key="submit_percentages"):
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
