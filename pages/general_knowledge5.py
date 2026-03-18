import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()


st.set_page_config(page_title="חידון תכנות", layout="wide")
st.title("💻 חידון תכנות")

questions = [
("מהי לולאה?", ["משתנה","חישוב","חזרה","פונקציה"], 2),
("איזו שפה זו Python?", ["שפת סימון","שפת תכנות","DB","OS"], 1),
("מה מדפיס print()?", ["קלט","פלט","קובץ","משתנה"], 1),
("if משמש ל־", ["לולאה","תנאי","מחלקה","קובץ"], 1),
("איזו לולאה קיימת בפייתון?", ["repeat","for","loop","cycle"], 1),
("מהו int?", ["טקסט","מספר","אמת/שקר","רשימה"], 1),
("== בודק:", ["השמה","שוויון","גדול","קטן"], 1),
("מהי פונקציה?", ["קובץ","מחלקה","קוד חוזר","משתנה"], 2),
("רשימה בפייתון?", ["()","{}","[]","<>"], 2),
("len עושה?", ["מדפיס","סופר","מוחק","שומר"], 1),

("מה משמעות else?", ["אם","תנאי","אחרת","לולאה"], 2),
("מהו משתנה בפייתון?", ["מספר","מקום בזיכרון לאחסון ערך","פונקציה","לולאה"], 1),
("איך יוצרים הערה בקוד בפייתון?", ["//","--","#","/* */"], 2),
("מה עושה הפקודה input()?", ["מייצרת פלט","מקבלת קלט מהמשתמש","מוחקת קובץ","משנה משתנה"], 1),
("מה ההבדל בין = ל־== בפייתון?", ["שניהם שווים","= להשמה, == להשוואה","== להשמה, = להשוואה","אין הבדל"], 1),
("מהו boolean?", ["מספר","טקסט","אמת או שקר","רשימה"], 2),
("איך יוצרים לולאת while?", ["while תנאי:","for תנאי:","loop תנאי:","repeat תנאי:"], 0),
("מה הפלט של print(2 + 3 * 4)?", ["20","14","24","18"], 1),
("מהו טיפוס הנתונים str?", ["מספר","טקסט","אמת/שקר","רשימה"], 1),
("איך מוסיפים איבר לרשימה בפייתון?", ["add()","append()","insert()","push()"], 1),

("מהי מחלקה (class)?", ["קבוצה של פונקציות","תבנית ליצירת אובייקטים","משתנה","לולאה"], 1),
("מהו מודול בפייתון?", ["קובץ קוד נפרד שניתן לייבא","משתנה","פונקציה","לולאה"], 0),
("איך מייבאים ספרייה בפייתון?", ["include","import","using","require"], 1),
("מה עושה הפקודה break?", ["עוצר את הלולאה","מעביר את הלולאה לשלב הבא","מדפיס טקסט","מגדיר משתנה"], 0),
("מהו try-except?", ["לולאה","טיפול בשגיאות","פונקציה","משתנה"], 1),
("מהו dict בפייתון?", ["רשימה","מילון","מספר","טקסט"], 1),
("איך מגדירים פונקציה בפייתון?", ["def function():","func function():","function():","define function():"], 0),
("מה הפלט של print(type(5))?", ["int","str","bool","float"], 0),
("איך כותבים לולאת for בפייתון?", ["for i in range():","for i to range():","for (i=0; i<n; i++)","foreach i in range:"], 0),
("מה עושה הפקודה continue?", ["מדלג על איטרציה בלולאה","עוצר את הלולאה","מדפיס טקסט","משנה משתנה"], 0),
]


answers = {}
for i,(q,opts,_) in enumerate(questions):
    answers[i] = st.radio(q, opts, index=None, key=i)

if st.button("סיום"):
    score = sum(
        1 for i,(_,opts,c) in enumerate(questions)
        if answers[i] and opts.index(answers[i]) == c
    )

    users = load_users()
    s = users[st.session_state.username]["stats"]
    s["xp"] += score * 10
    s["quizzes_completed"] += 1
    s["correct_total"] += score
    s["questions_total"] += len(questions)
    save_users(users)

    st.success(f"ציון: {score}/{len(questions)} | XP: {score*10}")
