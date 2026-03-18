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

st.title("🧮 אלגברה – ביטויים אלגבריים")

st.write("""
ביטוי אלגברי הוא משפט מתמטי שכולל מספרים, משתנים ופעולות חשבון,
אך אינו כולל סימן שוויון. ביטויים כאלה מאפשרים לנו לתאר מצבים כלליים
בצורה פשוטה וברורה.

אפשר לפשט ביטויים על־ידי צמצום איברים דומים, הוצאת גורם משותף
והפעלת סדר פעולות נכון.  
מי ששולט בביטויים אלגבריים מסוגל לפתור בעיות מורכבות יותר
ולהבין טוב יותר את חוקי המתמטיקה.

ביטויים אלגבריים הם שלב חשוב לקראת לימוד משוואות, פונקציות
וחשבון אינפיניטסימלי.
""")

QUESTIONS = [
("מהו ביטוי אלגברי?", ["שוויון", "מספר בלבד", "ביטוי עם משתנים ופעולות", "טקסט"], 2),
("כמה איברים יש בביטוי: 3x + 5?", ["1", "2", "3", "5"], 1),
("מהו איבר?", ["אות", "מספר בלבד", "חלק בתוך ביטוי", "משוואה"], 2),
("פשט: 2x + 3x", ["2x", "3x", "5x", "6x"], 2),
("פשט: 4a + a", ["4a", "5a", "6a", "a"], 1),
("מהו גורם משותף?", ["משהו אקראי", "מחבר איברים", "ערך משותף שאפשר להוציא", "פתרון"], 2),
("פשט: x + x + x", ["x", "2x", "3x", "4x"], 2),
("פשט: 6y - 2y", ["2y", "4y", "6y", "8y"], 1),
("מתי אפשר לחבר איברים?", ["תמיד", "רק אם אותו משתנה", "אף פעם", "רק במספרים"], 1),
("פשט: 10x + 5x", ["10x", "5x", "15x", "20x"], 2),
("פשט: 7a - 2a", ["3a", "4a", "5a", "6a"], 2),
("כמה משתנים ב־ 3xy?", ["1", "2", "3", "0"], 1),
("מהו קבוע?", ["אות", "מספר שאינו משתנה", "משתנה", "פעולה"], 1),
("פשט: x + 5 + x", ["x", "2x + 5", "x + 5x", "5x"], 1),
("למה פישוט חשוב?", ["סתם", "כדי להרשים", "כדי לעבוד מסודר", "אין צורך"], 2),
]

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
    s["xp"] += score * 10
    s["quizzes_completed"] += 1
    s["correct_total"] += score
    s["questions_total"] += len(QUESTIONS)
    save_users(users)

    st.success(f"תוצאה: {score}/{len(QUESTIONS)}")
