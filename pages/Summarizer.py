import streamlit as st
from utils import load_users, save_users

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

st.title("📝 מחולל סיכומים")

if not st.session_state.get("logged_in"):
    st.warning("אתה חייב להתחבר כדי להשתמש בסיכום!")
    st.stop()

text = st.text_area("הכנס טקסט לסיכום", height=200)

if st.button("סכם"):
    if len(text) < 10:
        st.error("הזן טקסט ארוך יותר.")
    else:
        st.info("יוצר סיכום...")

        # דוגמה בלבד - שים כאן את הקריאה שלך ל-API אמיתי
        summary = f"Summary:\n{text[:150]}..."

        st.success("הסיכום שלך:")
        st.write(summary)
