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

TITLE = "🏺 היסטוריה עתיקה"
SUMMARY_TITLE = "סיכום – היסטוריה עתיקה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/היסטוריה_עתיקה
- https://he.wikipedia.org/wiki/מצרים_העתיקה
- https://he.wikipedia.org/wiki/מסופוטמיה
- https://he.wikipedia.org/wiki/רומא_העתיקה
"""

QUESTIONS = [
    ("איזו תרבות הייתה אחת הראשונות בהיסטוריה?", ["מצרים העתיקה", "רומא", "יוון", "אימפריה הבריטית"], 0),
    ("איפה נולדה התרבות המסופוטמית?", ["בין נהרות הפרת והחידקל", "במערב אירופה", "באמריקה", "באפריקה"], 0),
    ("מה הייתה חשיבותם של הפירמידות במצרים?", ["קברי מלכים", "בתים", "בתי כנסת", "בתי ספר"], 0),
    ("מי היה הקיסר הידוע ביותר ברומא העתיקה?", ["יוליוס קיסר", "נפוליאון", "הנרי השמיני", "אלכסנדר הגדול"], 0),
    ("מהו שם הכתב העתיק במסופוטמיה?", ["כתב יתדות", "כתב לטיני", "כתב קירילי", "כתב הערבי"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
היסטוריה עתיקה עוסקת בתרבויות הראשונות שהשפיעו על התפתחות העולם המודרני.  
תרבויות אלו כוללות את מצרים העתיקה, מסופוטמיה, יוון ורומא.

הן תרמו בתחומי המדע, האמנות, הדת והחברה, והשאירו מורשת תרבותית עשירה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_history_ancient")

if st.button("סיום החידון", key="submit_history_ancient"):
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
