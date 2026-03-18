import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="פיזיקה", layout="wide")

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

TITLE = "⚛️ פיזיקה"
SUMMARY_TITLE = "סיכום – פיזיקה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/פיזיקה
- https://he.wikipedia.org/wiki/כוח
- https://he.wikipedia.org/wiki/אנרגיה
"""

QUESTIONS = [
    ("מהו כוח בפיזיקה?", ["כוח הוא דחיפה או משיכה", "כוח הוא משקל", "כוח הוא מהירות", "כוח הוא מרחק"], 0),
    ("מהי אנרגיה?", ["יכולת לבצע עבודה", "מסה של גוף", "מהירות תנועה", "זמן של אירוע"], 0),
    ("מהי הנוסחה של חוק ניוטון השני?", ["F=ma", "E=mc^2", "V=IR", "P=mv"], 0),
    ("מהו חוק שימור האנרגיה?", ["אנרגיה אינה נוצרת ואינה מתה", "אנרגיה יכולה להיעלם", "אנרגיה היא תמיד קבועה", "כוח הוא אנרגיה"], 0),
    ("מהי מהירות?", ["מרחק חלקי זמן", "כוח חלקי מסה", "אנרגיה חלקי מסה", "מרחק כפול זמן"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
פיזיקה היא המדע החוקר את התופעות הפיזיקליות בעולם: תנועה, כוח, אנרגיה, חומר וגלים.  
היא הבסיס להבנת חוקי הטבע ולפיתוח טכנולוגיות.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_physics")

if st.button("סיום החידון", key="submit_physics"):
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
