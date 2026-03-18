import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="כימיה", layout="wide")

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

TITLE = "⚗️ כימיה"
SUMMARY_TITLE = "סיכום – כימיה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/כימיה
- https://he.wikipedia.org/wiki/אטום
- https://he.wikipedia.org/wiki/טבלה_מחזורית
"""

QUESTIONS = [
    ("מהו אטום?", ["היחידה הבסיסית של חומר", "מסה של גוף", "חלקיק חשמלי", "חומר נוזלי"], 0),
    ("מהי הטבלה המחזורית?", ["טבלה של יסודות כימיים", "רשימת משוואות", "רשימת חומרים", "טבלה של גזים בלבד"], 0),
    ("מהו מול?", ["כמות חומר הכוללת 6.02×10²³ חלקיקים", "מסה של חומר", "נפח של חומר", "כוח בין אטומים"], 0),
    ("מהי תגובה כימית?", ["שינוי בחומרים ליצירת חומרים חדשים", "שינוי בצבע", "תנועה של חלקיקים", "טמפרטורה"], 0),
    ("מהו אלקטרון?", ["חלקיק טעון שלילי", "אטום", "יונים", "גרעין"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
כימיה היא המדע החוקר את החומרים, המבנה שלהם, התגובות ביניהם והחומרים החדשים שנוצרים.  
היא מסייעת להבנת תהליכים טבעיים ותעשייתיים.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_chemistry")

if st.button("סיום החידון", key="submit_chemistry"):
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
