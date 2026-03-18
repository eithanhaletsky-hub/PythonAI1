import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(layout="wide")

st.markdown("""
<style>
.page-box{background:#f5f5f5;padding:20px;border-radius:10px;}
.quiz-box{background:#ffffff;padding:20px;border-radius:10px;border:1px solid #ddd;}
</style>
""", unsafe_allow_html=True)


TITLE = "📘 ביטויים אלגבריים"
SUMMARY_TITLE = "סיכום – ביטויים אלגבריים"
WIKIS = """
🔗 קישורים:
- https://he.wikipedia.org/wiki/ביטוי_אלגברי
- https://he.wikipedia.org/wiki/איבר_(מתמטיקה)
"""

QUESTIONS = [
    ("מהו איבר בביטוי?", ["חלק בין פלוסים/מינוסים", "רק מספר", "רק משתנה", "רק משוואה"], 0),
    ("כמה איברים יש בביטוי: 3x + 5y - 2?", ["1", "2", "3", "4"], 2),
    ("מהו ביטוי תקין?", ["3x + 2", "=", "?", "רק מספר"], 0),
    ("מהו קבוע?", ["מספר שלא משתנה", "משתנה", "אות", "תוצאה"], 0),
    ("מה עושים כשמפשטים ביטוי?", ["מאחדים איברים דומים", "מחסרים הכל", "מוחקים", "לא עושים כלום"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)

st.write("""
ביטוי אלגברי הוא משפט מתמטי המורכב ממספרים, משתנים ופעולות.  
לדוגמה:  
3x + 2y − 5  

האיברים הם החלקים המופרדים על־ידי סימני + או −.  
משתנה הוא אות המייצגת מספר לא ידוע. קבוע הוא מספר שאינו משתנה.

מטרת העבודה עם ביטויים היא לפשט, לאחד איברים דומים ולהבין את המבנה שלהם.  
ככל שמבינים טוב יותר ביטויים – המשוואות נעשות הרבה יותר קלות.
""")

st.markdown('</div>', unsafe_allow_html=True)

# -------- QUIZ ----------
st.subheader("🧠 חידון")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, index=None, key=f"q{i}")

if st.button("סיום החידון"):
    score = sum(
        1 for i, (_, opts, c) in enumerate(QUESTIONS)
        if answers[i] and opts.index(answers[i]) == c
    )

    users = load_users()
    s = users[st.session_state.username]["stats"]
    s["xp"] += score * 12        # קצת יותר XP מתרגיל רגיל
    s["quizzes_completed"] += 1
    s["correct_total"] += score
    s["questions_total"] += len(QUESTIONS)
    save_users(users)

    st.success(f"תוצאה: {score}/{len(QUESTIONS)}")

st.markdown('</div>', unsafe_allow_html=True)

st.subheader("מקורות")
st.write(WIKIS)
