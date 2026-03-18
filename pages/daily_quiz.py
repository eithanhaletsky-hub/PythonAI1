import streamlit as st
import datetime
from utils import load_users, save_users

# ---- LOGIN CHECK ----
if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="חידה יומית", layout="wide")
st.title("🧠 החידה היומית – גרסה מתקדמת")

users = load_users()
user = users[st.session_state.username]

today = str(datetime.date.today())

if "daily" not in user:
    user["daily"] = {
        "last_date": "",
        "completed": False,
        "streak": 0
    }

daily = user["daily"]

# -------- בדיקה אם נפתרה היום --------
if daily["last_date"] == today and daily["completed"]:
    st.success("כבר פתרת את החידה היומית היום 🎉 תחזור מחר!")
    st.stop()

# -------- חידה יומית --------
riddle_text = """
שלושה חברים החליטו ללכת יחד למסעדה. הם הזמינו ארוחה שעלתה 90 ש״ח.
כל אחד שילם 30 ש״ח.

בעל המסעדה החליט לתת להם הנחה של 15 ש״ח,
והחזיר למלצר את הכסף כדי שייתן להם אותו בחזרה.

המלצר החליט לשמור לעצמו 6 ש״ח, ואת השאר חילק בין שלושת החברים.
כל אחד קיבל 3 ש״ח בחזרה.

עכשיו:
כל חבר בעצם שילם 27 ש״ח (כי 30 – 3 = 27).
3 × 27 = 81
והמלצר לקח 6 ש״ח
81 + 6 = 87

אבל הרי הארוחה עלתה 90… אז **לאן נעלמו 3 שקלים?**
"""

ANSWER = "לא נעלמו"

st.write(riddle_text)

answer = st.text_input("✍️ מה התשובה שלך? (אפשר בעברית / קצר וברור)").strip()

if st.button("שלח פתרון"):
    if answer == "":
        st.warning("כתוב תשובה לפני שליחה")
    else:
        daily["last_date"] = today
        daily["completed"] = True

        if answer.replace(" ", "") in ["לאנעלמו","איןספירהנכונה","איןטעות","אין"]:
            daily["streak"] += 1
            gained = 50 + daily["streak"] * 10
            users[st.session_state.username]["stats"]["xp"] += gained

            save_users(users)
            st.success(f"✔️ תשובה נכונה! הרווחת {gained} XP 🎉")
            st.info("הכסף לא נעלם – פשוט חישבו חישוב שגוי. צריך לחבר 81 + 9 (מה שחזר) וזה 90.")
        else:
            daily["streak"] = 0
            save_users(users)
            st.error("❌ תשובה לא נכונה… נסה שוב מחר!")
            st.info("פתרון: הכסף לא נעלם. 81 זה מה ששולם + 9 שחזר = 90.")
