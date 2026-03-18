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

TITLE = "📚 אנגלית – אוצר מילים"
SUMMARY_TITLE = "סיכום – אוצר מילים באנגלית"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/אוצר_מילים
- https://he.wikipedia.org/wiki/מילון_אנגלי
- https://en.wikipedia.org/wiki/Vocabulary
"""

QUESTIONS = [
    ("מה הפירוש של המילה 'apple'?", ["תפוח", "אגס", "בננה", "אורז"], 0),
    ("מהו המילה הנכונה ל'כלב' באנגלית?", ["dog", "cat", "bird", "fish"], 0),
    ("מהי המשמעות של המילה 'happy'?", ["שמח", "עצוב", "כועס", "עייף"], 0),
    ("איך אומרים 'בית' באנגלית?", ["house", "car", "school", "garden"], 0),
    ("מה הפירוש של המילה 'book'?", ["ספר", "עיפרון", "מחשב", "כסא"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
אוצר מילים באנגלית הוא הבסיס להבנת השפה ולתקשורת יעילה.  
הרחבת אוצר המילים מאפשרת דיבור, קריאה וכתיבה ברמה גבוהה יותר.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_english_vocab")

if st.button("סיום החידון", key="submit_english_vocab"):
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
