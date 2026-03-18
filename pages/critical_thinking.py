import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="חשיבה ביקורתית", layout="wide")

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

TITLE = "🧠 חשיבה ביקורתית"
SUMMARY_TITLE = "סיכום – חשיבה ביקורתית"
WIKI_LINKS = """
🔗 קישורים להעמקה:
- https://he.wikipedia.org/wiki/חשיבה_ביקורתית
- https://he.wikipedia.org/wiki/טיעון
- https://he.wikipedia.org/wiki/הטיית_אישור
"""

QUESTIONS = [
    ("מהי חשיבה ביקורתית?", ["יכולת לבחון ולהעריך מידע", "קבלת כל מידע ללא שאלות", "אמונה עיוורת", "זיכרון טוב"], 0),
    ("מהי הטיית אישור?", ["נטייה לקבל מידע התומך בדעה קיימת", "נטייה לסרב לשינויים", "זיכרון לקוי", "אי הבנת נושא"], 0),
    ("מהו טיעון?", ["סדרה של טענות לתמיכה במסקנה", "שאלה פתוחה", "תגובה רגשית", "דעה"], 0),
    ("איך ניתן לשפר חשיבה ביקורתית?", ["לשאול שאלות ולבדוק עובדות", "להאמין במהירות לכל דבר", "להימנע מלבחון מידע", "להקשיב רק לחברים"], 0),
    ("מהי סכנה בחשיבה לא ביקורתית?", ["קבלת מידע מוטעה", "למידה מהירה", "הבנה עמוקה", "יצירתיות"], 0),
]

st.title(TITLE)

st.markdown('<div class="page-box">', unsafe_allow_html=True)
st.subheader(SUMMARY_TITLE)
st.write("""
חשיבה ביקורתית היא היכולת לבחון, לנתח ולהעריך מידע באופן שקול, על מנת לקבל החלטות מושכלות ולהימנע מהטעיות.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.subheader("🧠 חידון – בדקו את הידע שלכם")
st.markdown('<div class="quiz-box">', unsafe_allow_html=True)

answers = {}
for i, (q, opts, _) in enumerate(QUESTIONS):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"q{i}_critical")

if st.button("סיום החידון", key="submit_critical"):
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
