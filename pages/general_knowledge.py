import streamlit as st

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()


st.set_page_config(page_title="ידע כללי", layout="wide")
st.title("🧠 חידוני ידע כללי")

for i in range(1, 6):
    if st.button(f"חידון ידע כללי {i}"):
        st.switch_page(f"pages/general_Knowledge{i}.py")
