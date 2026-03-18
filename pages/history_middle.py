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

TITLE = "🏰 ימי הביניים"
SUMMARY_TITLE = "סיכום – ימי הביניים"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/ימי_הביניים
- https://he.wikipedia.org/wiki/אביר
- https://he.wikipedia.org/wiki/טירה
- https://he.wikipedia.org/wiki/פיאודליזם
"""

QUESTIONS = [
    ("מי היו האבירים בימי הביניים?", ["לוחמים עם שריון", "מלכים", "איכרים", "סוחרים"], 0),
    ("מהי טירה?", ["מבנה מגננה ומגורים", "סוג של נשק", "כפר קטן", "כנסייה"], 0),
    ("מהו פיאודליזם?", ["מערכת חברתית-כלכלית", "סוג של מאכל", "טקס דתי", "שיטה חקלאית"], 0),
    ("באיזה מאפיין נודעה תקופת ימי הביניים?", ["שימוש בשריון וברכיבה על סוסים", "התפתחות התעשייה", "טיסות חלל", "המצאת האינטרנט"], 0),
    ("מה הייתה חשיבותם של הטירות?", ["הגנה ובסיס שלטוני", "בתי ספר", "שווקים", "מרכזי תרבות"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
ימי הביניים הם תקופה בהיסטוריה שהתאפיינה במבנים חברתיים מורכבים, כמו פיאודליזם, ובמאבקים צבאיים בין אבירים וטירות.  
התקופה השפיעה רבות על התפתחות אירופה ועל ההיסטוריה העולמית.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_medieval")

if st.button("סיום החידון", key="submit_medieval"):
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
