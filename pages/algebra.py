import streamlit as st

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(layout="wide")
st.title("🧮 אלגברה")

st.write("""
כאן תוכלו ללמוד שלב אחר שלב את יסודות האלגברה.
בחרו נושא:
""")

col1, col2 = st.columns(2)

with col1:
    st.button("📘 ביטויים אלגבריים", on_click=lambda: st.switch_page("pages/algebra_expressions.py"))
    st.button("➗ משוואות פשוטות", on_click=lambda: st.switch_page("pages/algebra_equations_basic.py"))

with col2:
    st.button("🧠 משוואות מורכבות", on_click=lambda: st.switch_page("pages/algebra_equations_advanced.py"))
    st.button("📏 סדר פעולות", on_click=lambda: st.switch_page("pages/algebra_rules.py"))
