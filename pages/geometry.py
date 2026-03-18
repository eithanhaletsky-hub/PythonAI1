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

TITLE = "📐 גאומטריה"
SUMMARY_TITLE = "סיכום – גאומטריה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/גאומטריה
- https://he.wikipedia.org/wiki/משולש
- https://he.wikipedia.org/wiki/מעגל
"""

QUESTIONS = [
    ("כמה סכום הזוויות במשולש?", ["90°", "180°", "360°", "270°"], 1),
    ("מהו רדיוס המעגל?", ["הקוטר", "חצי הקוטר", "היקף המעגל", "אורך קו המשיק"], 1),
    ("כמה צלעות יש למלבן?", ["2", "3", "4", "5"], 2),
    ("מה זה קו משיק למעגל?", ["קו החותך את המעגל בשתי נקודות", "קו החותך במרכז המעגל", "קו הנוגע במעגל בנקודה אחת", "קו בתוך המעגל"], 2),
    ("מה הנוסחה לשטח מלבן?", ["אורך + רוחב", "אורך × רוחב", "אורך × 2", "רוחב × 2"], 1),
    ("מהו סוג המשולש שיש לו שלוש צלעות שוות?", ["משולש שווה שוקיים", "משולש שווה צלעות", "משולש ישר זווית", "משולש חד זווית"], 1),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
גאומטריה היא ענף במתמטיקה שעוסק בצורות, גדלים ומיקומים במרחב.  
היא כוללת חקירה של נקודות, קווים, משטחים, וזוויות.

באמצעות גאומטריה ניתן לחשב שטחים, היקפים, זוויות ועוד, שימושי בתחומים רבים כמו הנדסה, אדריכלות, פיזיקה ועוד.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_geo")

if st.button("סיום החידון", key="submit_geo"):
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
