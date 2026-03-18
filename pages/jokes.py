import streamlit as st
import random

st.set_page_config(page_title="בדיחות", layout="wide")
st.title("😂 בדיחות חכמות")

jokes = [
    "למתכנת יש רק שתי בעיות: שמות משתנים ו־Cache.",
    "למה ספר מתמטיקה עצוב? כי יש לו יותר מדי בעיות.",
    "מורה להיסטוריה לעולם לא מאחר – הוא פשוט תמיד נמצא בעבר."
]

if st.button("ספר לי בדיחה"):
    st.success(random.choice(jokes))
