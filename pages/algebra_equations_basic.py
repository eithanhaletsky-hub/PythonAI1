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

st.title("🧮 אלגברה – משוואות")

st.write("""
משוואות הן לב האלגברה. משוואה היא שוויון מתמטי שבו יש משתנה לא ידוע,
והמטרה שלנו היא למצוא את הערך שלו כך שהשוויון יהיה נכון.  

משוואות מאפשרות לנו לפתור בעיות מחיי היום־יום:
חישובי כסף, זמן, מרחק, מהירות ועוד.  
על־ידי ביצוע פעולות הפוכות משני צידי המשוואה,
אנחנו מצליחים "לבודד" את המשתנה ולגלות את ערכו.

כאשר עובדים נכון עם משוואות, מפתחים חשיבה מסודרת, לוגית,
ויכולת להתמודד עם בעיות מורכבות יותר בהמשך הלימודים.
""")

QUESTIONS = [
("כמה הוא x במשוואה x + 9 = 14?", ["3", "4", "5", "6"], 2),
("מהי הפעולה הנכונה כדי לבודד x במשוואה x + 5 = 20?", ["כפל", "חילוק", "חיסור", "שום דבר"], 2),
("כמה פתרונות ל־ x + 3 = x + 8?", ["אין", "אחד", "אינסוף", "שניים"], 0),
("כמה הוא x במשוואה 3x = 12?", ["2", "3", "4", "6"], 2),
("מה ערך x: 2x + 4 = 10?", ["2", "3", "4", "5"], 1),
("מה עושים כשמעבירים אגף?", ["מוסיפים", "מבצעים פעולה הפוכה", "מכפילים", "ניחוש"], 1),
("x/2 = 8 כמה x?", ["8", "12", "14", "16"], 3),
("x - 5 = 0 כמה x?", ["0", "5", "10", "15"], 1),
("מהו פתרון?", ["ניחוש", "מספר שמקיים משוואה", "הגדול ביותר", "כל מספר"], 1),
("3x = 3 כמה x?", ["0", "1", "3", "9"], 1),
("x + x = 10 כמה x?", ["2", "4", "5", "10"], 2),
("2x + 6 = 6 כמה x?", ["0", "2", "3", "6"], 0),
("4x = 20 כמה x?", ["4", "5", "6", "8"], 1),
("x - 10 = 5 כמה x?", ["5", "10", "15", "20"], 2),
("אם שני אגפים שווים – מה זה אומר?", ["יש פתרון", "אין פתרון", "תלוי", "תמיד 0"], 0),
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
