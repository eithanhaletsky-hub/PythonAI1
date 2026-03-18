import streamlit as st
import os
import json
from utils import load_users, save_users
from levels import get_level, get_next_level_xp
import datetime

st.set_page_config(page_title="לומדת־על", layout="wide")

# --------------------
# Session State
# --------------------
if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

st.title("📚 לומדת־על")

# --------------------
# לא מחובר
# --------------------
if not st.session_state.logged:
    st.warning("יש להתחבר כדי להמשיך")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔐 התחברות", use_container_width=True):
            st.switch_page("pages/login.py")

    with col2:
        if st.button("📝 הרשמה", use_container_width=True):
            st.switch_page("pages/signup.py")

    st.stop()

# --------------------
# מחובר
# --------------------
users = load_users()
username = st.session_state.username
user = users[username]

today = datetime.date.today()
last_date_str = user["stats"].get("last_date", "")

if last_date_str:
    last_date = datetime.date.fromisoformat(last_date_str)
    if last_date == today:
        pass
    elif (today - last_date).days == 1:
        user["stats"]["streak"] += 1
    else:
        user["stats"]["streak"] = 1
else:
    user["stats"]["streak"] = 1

user["stats"]["last_date"] = str(today)
save_users(users)

st.success(f"מחובר כ־{username}")

# ============================
# מקצועות לימוד
# ============================
st.subheader("📖 מקצועות לימוד")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🌍 גאוגרפיה", use_container_width=True):
        st.switch_page("pages/geography.py")
    if st.button("📘 מתמטיקה", use_container_width=True):
        st.switch_page("pages/math.py")

with col2:
    if st.button("🇬🇧 אנגלית", use_container_width=True):
        st.switch_page("pages/english.py")
    if st.button("💻 תכנות", use_container_width=True):
        st.switch_page("pages/programming.py")

with col3:
    if st.button("📜 היסטוריה", use_container_width=True):
        st.switch_page("pages/history.py")
    if st.button("🧠 ידע כללי", use_container_width=True):
        st.switch_page("pages/general_knowledge.py")

st.divider()

# ============================
# כלים
# ============================
st.subheader("⚙️ מערכת הלמידה")

col_a, col_b, col_c = st.columns(3)

with col_a:
    if st.button("📊 סטטיסטיקות אישיות", use_container_width=True):
        st.switch_page("pages/stats.py")

with col_b:
    if st.button("🧩 חידה יומית", use_container_width=True):
        st.switch_page("pages/daily_quiz.py")

with col_c:
    if st.button("🚪 התנתקות", use_container_width=True):
        st.session_state.logged = False
        st.session_state.username = ""
        st.rerun()

st.divider()

# ============================
# פיתוח אישי
# ============================
st.subheader("🌟 פיתוח עצמי")

col_x, col_y, col_z = st.columns(3)

with col_x:
    if st.button("🔥 מוטיבציה והשראה", use_container_width=True):
        st.switch_page("pages/motivation.py")
    if st.button("🎯 איך להצליח באמת", use_container_width=True):
        st.switch_page("pages/how_to_succeed.py")

with col_y:
    if st.button("🧠 חידות לוגיקה", use_container_width=True):
        st.switch_page("pages/logic_riddles.py")
    if st.button("😂 בדיחות", use_container_width=True):
        st.switch_page("pages/jokes.py")

with col_z:
    if st.button("🤯 עובדות מעניינות", use_container_width=True):
        st.switch_page("pages/facts.py")
    if st.button("מיומנויות כלליות", use_container_width=True):
        st.switch_page("pages/General_skills.py")
    if st.button("🔬 מדעים", use_container_width=True):
        st.switch_page("pages/science.py")

if st.button("🎓 מעבר לקורסים"):
    st.switch_page("pages/courses.py")