import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="טכניקות למידה", layout="wide")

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

TITLE = "📚 טכניקות למידה"
SUMMARY_TITLE = "סיכום – טכניקות למידה"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/למידה
- https://en.wikipedia.org/wiki/Study_skills
"""

QUESTIONS = [
    ("מהי שיטת למידה אפקטיבית?", ["למידה פעילה וחזרה מפוצלת", "קריאה פעם אחת", "העתקה ללא הבנה", "שכחה מהירה"], 0),
    ("מהי שיטת הפומודורו?", ["חלוקה לזמנים של למידה ומנוחה", "למידה ללא הפסקות", "קריאת טקסטים ארוכים", "שינון מילים בלבד"], 0),
    ("איך ניתן לשפר זכירה?", ["חזרה מרווחת ותרגול פעיל", "קריאה שקטה בלבד", "העתקה חוזרת", "הימנעות מלמידה"], 0),
    ("מה תפקיד הסיכומים?", ["לעזור להבנה ולזכור חומר", "להחליף למידה", "להוסיף בלבול", "לא חשוב"], 0),
    ("מהי למידה עצמאית?", ["למידה עם יוזמה והבנה עצמית", "האזנה בלבד", "קריאת טקסטים ללא הפסקה", "העתקה"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
טכניקות למידה הן שיטות שמסייעות לשפר את היעילות והאפקטיביות של תהליך הלמידה.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_study")

if st.button("סיום החידון", key="submit_study"):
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
