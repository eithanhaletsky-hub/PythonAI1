import streamlit as st
import random

st.set_page_config(page_title="עובדות מעניינות", layout="wide")
st.title("🤯 עובדות שמפתיעות את המוח")

facts = [
    "לירח יש רעידות ירח – כמו רעידות אדמה!",
    "המוח שלך צורך יותר אנרגיה מכל איבר אחר.",
    "מים חמים קופאים מהר יותר מקרים – אפקט מפמבה."
]

if st.button("תן לי עובדה"):
    st.info(random.choice(facts))
