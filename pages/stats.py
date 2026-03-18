import streamlit as st
from utils import load_users
from levels import get_level

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()


st.title("📊 סטטיסטיקות אישיות")

users = load_users()
user = users.get(st.session_state.username)

if not user:
    st.error("משתמש לא נמצא")
    st.stop()

stats = user["stats"]

xp = stats["xp"]
level = get_level(xp)

st.metric("🎖️ דרגה", level)
st.metric("🏆 XP", stats["xp"])
st.metric("📘 חידונים שבוצעו", stats["quizzes_completed"])
st.metric("✔ תשובות נכונות", stats["correct_total"])
st.metric("❓ סך שאלות", stats["questions_total"])

if stats["questions_total"] > 0:
    accuracy = int(
        (stats["correct_total"] / stats["questions_total"])
    )
    st.progress(accuracy / 100)
    st.write(f"אחוז הצלחה: {accuracy}%")

users = load_users()
stats = users[st.session_state.username]["stats"]

level = get_level(stats["xp"])

st.title("📊 הסטטיסטיקות שלי")
st.subheader(f"🎖 דרגה: Level {level}")
st.write(f"🏆 XP כולל: {stats['xp']}")
st.write(f"🧠 חידונים שבוצעו: {stats['quizzes_completed']}")
st.write(f"✔ תשובות נכונות: {stats['correct_total']} / {stats['questions_total']}")