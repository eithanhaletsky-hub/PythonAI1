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

TITLE = "📝 אנגלית – דקדוק"
SUMMARY_TITLE = "סיכום – דקדוק באנגלית"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/דקדוק_אנגלי
- https://en.wikipedia.org/wiki/English_grammar
- https://www.grammarly.com/blog/grammar/
"""

QUESTIONS = [
    ("מהו הפועל במשפט: 'She walks to school'?", ["walks", "She", "school", "to"], 0),
    ("מה הסדר הנכון במשפט באנגלית?", ["נושא - פועל - מושא", "פועל - נושא - מושא", "מושא - נושא - פועל", "נושא - מושא - פועל"], 0),
    ("איזו מילה היא כינוי גוף?", ["he", "house", "run", "quickly"], 0),
    ("מהו הזמן של המשפט: 'They are eating'?", ["הווה מתמשך", "עבר פשוט", "עתיד", "הווה פשוט"], 0),
    ("מהי המטרה של מילת הקישור 'but'?", ["להביע ניגוד", "להוסיף מידע", "להסביר סיבה", "לתאר זמן"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
דקדוק באנגלית הוא מערכת החוקים לבניית משפטים נכונים ומובנים.  
הבנת דקדוק מאפשרת תקשורת ברורה וכתיבה נכונה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_english_grammar")

if st.button("סיום החידון", key="submit_english_grammar"):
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
