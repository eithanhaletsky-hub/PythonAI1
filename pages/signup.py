import streamlit as st
from utils import load_users, save_users

st.title("📝 הרשמה")

username = st.text_input("בחר שם משתמש")
password = st.text_input("בחר סיסמה", type="password")

if st.button("צור חשבון"):
    if not username or not password:
        st.error("יש למלא שם משתמש וסיסמה")
        st.stop()

    users = load_users()

    if username in users:
        st.error("שם המשתמש כבר קיים")
    else:
        users[username] = {
            "password": password,
            "stats": {
                "xp": 0,
                "quizzes_completed": 0,
                "correct_total": 0,
                "questions_total": 0
            }
        }

        save_users(users)
        st.success("ההרשמה הצליחה 🎉")
        st.switch_page("pages/login.py")
