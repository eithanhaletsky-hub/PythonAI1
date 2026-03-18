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

TITLE = "✖️ חזקות"
SUMMARY_TITLE = "סיכום – חזקות"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/חזקה
- https://he.wikipedia.org/wiki/חוקי_חזקות
"""

QUESTIONS = [
    ("מהי משמעותה של חזקה?", ["כפל חוזר", "חיבור חוזר", "חיסור", "חילוק"], 0),
    ("מהו הערך של 2^3?", ["6", "8", "9", "12"], 1),
    ("מהו הערך של 5^0?", ["0", "1", "5", "5^0"], 1),
    ("מהו 10^2?", ["10", "20", "100", "1000"], 2),
    ("מהי חוק הכפל של חזקות?", ["a^m × a^n = a^(m+n)", "a^m + a^n = a^(m+n)", "a^m - a^n = a^(m-n)", "a^m × a^n = a^(m×n)"], 0),
    ("מה קורה כשחזקה שלילית?", ["מכפילים במספר שלילי", "הופכים את המספר למכנה", "מוסיפים 1", "אין משמעות"], 1),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
חזקה היא דרך לתאר כפל חוזר של מספר בעצמו.  
לדוגמה, 2 בחזקה 3 פירושו 2 × 2 × 2.

חוקי החזקות עוזרים לנו לפשט ביטויים מתמטיים ולחשב חזקות בצורה יעילה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_powers")

if st.button("סיום החידון", key="submit_powers"):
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
