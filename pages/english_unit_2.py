import streamlit as st
from utils import load_users, save_users

# ---- LOGIN CHECK ----
if "logged" not in st.session_state or not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

if "username" not in st.session_state or st.session_state.username == "":
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

users = load_users()
user = users[st.session_state.username]

eng = user["courses"]["english"]

st.set_page_config(layout="wide")

st.title("Unit 2 – Present Simple")

st.write("""
ביחידה זו נלמד את **זמן ה־Present Simple**:
- משמש לדברים קבועים
- הרגלים
- עובדות
- פעולות שחוזרות

**מבנה:**
I / You / We / They → **Verb רגיל**
He / She / It → **Verb + s**

**דוגמאות:**
I play football  
She plays football  
They live in Israel  
He works every day
""")

st.subheader("❓ שימוש בשלילה")
st.write("""
I do not (don't) play  
She does not (doesn't) play

שימי לב:
❗ בפועל אחרי does/doesn't – **לא מוסיפים s**
""")

st.divider()

# ---------------- QUIZ ----------------
st.subheader("🧠 חידון")

questions = [
    ("בחר את המשפט הנכון", ["She play football", "She plays football", "She playing football"], 1),
    ("בחר את המשפט הנכון", ["They lives here", "They live here", "They is live here"], 1),
    ("איך אומרים: הוא עובד כל יום?", ["He work every day", "He works every day", "He working every day"], 1),
    ("בחר את המשפט הנכון", ["I plays games", "I play games", "I am play games"], 1),
    ("בחר את השלילה הנכונה", ["She don't play", "She doesn't play", "She not play"], 1),
    ("בחר את המשפט הנכון", ["He do homework", "He does homework", "He doing homework"], 1),
    ("איך אומרים: הם גרים בישראל?", ["They live in Israel", "They lives in Israel", "They is live in Israel"], 0),
    ("בחר את המשפט הנכון", ["We works together", "We work together", "We working together"], 1),
    ("בחר את השלילה הנכונה", ["I doesn't play", "I don't play", "I not play"], 1),
    ("בחר את הנכון", ["It play", "It plays", "It playing"], 1),
    ("בחר את המשפט הנכון", ["She go to school", "She goes to school", "She going to school"], 1),
    ("איך אומרים: הוא גר בתל אביב?", ["He live in Tel Aviv", "He lives in Tel Aviv", "He is live in Tel Aviv"], 1),
    ("בחר את המשפט הנכון", ["They plays football", "They play football", "They are play football"], 1),
    ("בחר את השלילה הנכונה", ["He don't work", "He doesn't work", "He no work"], 1),
    ("בחר את המשפט הנכון", ["My dog like food", "My dog likes food", "My dog liking food"], 1),
    ("איך אומרים: אנחנו עובדים כל יום?", ["We works every day", "We work every day", "We are work every day"], 1),
    ("בחר את המשפט הנכון", ["Does he play?", "Do he play?", "He does play?"], 0),
    ("בחר את המשפט הנכון", ["Do she live here?", "Does she live here?", "She does live here?"], 1),
    ("בחר את הנכון", ["The sun rise in the east", "The sun rises in the east", "The sun rising in the east"], 1),
    ("בחר את השלילה הנכונה", ["They doesn't live here", "They don't live here", "They not live here"], 1),
]

answers = {}
for i, (q, opts, _) in enumerate(questions):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"unit2_q{i}")

if st.button("סיום חידון"):
    score = 0
    for i, (_, opts, correct_idx) in enumerate(questions):
        if answers[i] == opts[correct_idx]:
            score += 1

    st.success(f"ניקוד: {score} מתוך {len(questions)}")

    if score == len(questions):
        st.success("🎉 סיימת את Unit 2! נפתח Unit 3")

        users = load_users()
        user = users[st.session_state.username]

        if user["courses"]["english"]["unit"] < 2:
            user["courses"]["english"]["unit"] = 2

        user["stats"]["xp"] += 300  # בונוס קטן
        save_users(users)

st.divider()

if st.button("⬅️ חזרה ל-World 1"):
    st.switch_page("pages/english_world_1.py")
