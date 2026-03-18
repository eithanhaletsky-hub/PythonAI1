import streamlit as st
from utils import load_users, save_users

# --------------------
# Session State
# --------------------
if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

# --------------------
# UI
# --------------------
st.title("🔐 התחברות")

username = st.text_input("שם משתמש")
password = st.text_input("סיסמה", type="password")

if st.button("התחבר"):
    users = load_users()

    if username in users and users[username]["password"] == password:
        st.session_state.logged = True
        st.session_state.username = username
        st.success("התחברת בהצלחה")
        st.switch_page("main.py")
    else:
        st.error("שם משתמש או סיסמה שגויים")
