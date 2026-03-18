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

st.title("🧮 אלגברה – מתקדם")

st.write("""
בשלב זה האלגברה הופכת לכלי עוצמתי יותר.  
אנו מתחילים לעבוד עם משוואות מורכבות יותר, ביטויים הכוללים מספר משתנים,
ושימוש בחוקים אלגבריים חשובים כמו חוק הפילוג, הסדר והקיבוץ.

היכולת לעבוד עם אלגברה מתקדמת מאפשרת לעבור לנושאים חשובים כמו פונקציות,
גרפים, פיזיקה מתמטית, מדעי המחשב ועוד.  

שליטה בשלב זה מפתחת דיוק, חשיבה אסטרטגית
והבנה עמוקה של מבנה המתמטיקה.
""")

QUESTIONS = [
("כמה הוא x: 2x + 4 = 16?", ["4", "5", "6", "8"], 0),
("פשט: 2(x + 3)", ["2x + 3", "x + 6", "2x + 6", "6x"], 2),
("כמה הוא x: x/3 = 5?", ["5", "8", "10", "15"], 3),
("פשט: 3(x + 2)", ["3x + 2", "3x + 6", "6x", "9x"], 1),
("x + x + 5 = ?", ["x", "2x", "2x + 5", "5x"], 2),
("כמה פתרונות ל־ 2x = 2x?", ["אין", "אחד", "אינסוף", "שניים"], 2),
("פשט: 4(x + 1)", ["4x + 1", "4x + 4", "5x", "4"], 1),
("x^2 פירושו:", ["x", "2x", "x כפול x", "x לחלק 2"], 2),
("כמה הוא x: 5x = 25?", ["2", "4", "5", "6"], 2),
("פשט: 6(x - 1)", ["6x - 1", "6x - 6", "x - 6", "6"], 1),
("x + 3 = 3 + x?", ["נכון תמיד", "רק לפעמים", "אף פעם", "לא יודעים"], 0),
("כמה הוא x: 2x - 4 = 0?", ["2", "4", "6", "8"], 0),
("פשט: x + x + x + x", ["2x", "3x", "4x", "x"], 2),
("כמה הוא x: 10 - x = 4?", ["2", "4", "6", "8"], 2),
("למה חשוב לפתח אלגברה?", ["לא חשוב", "רק לבית ספר", "לחשיבה והצלחה", "רק למורים"], 2),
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
