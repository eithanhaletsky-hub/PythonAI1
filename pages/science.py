import streamlit as st

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="מדעים", layout="wide")
st.title("🔬 מדעים")

st.write("""
כאן תלמדו תחומים עיקריים במדעים:
- פיזיקה
- כימיה
- ביולוגיה
""")

col1, col2 = st.columns(2)

with col1:
    if st.button("פיזיקה"):
        st.switch_page("pages/physics.py")
    if st.button("כימיה"):
        st.switch_page("pages/chemistry.py")

with col2:
    if st.button("ביולוגיה"):
        st.switch_page("pages/biology.py")

st.subheader("📘 סיכום כללי – מדעים")

st.write("""
המדעים עוסקים בחקר הטבע, התופעות הפיזיקליות, הכימיות והביולוגיות שסביבנו.  
הם מהווים בסיס להבנה של העולם ומפתח לטכנולוגיה וחדשנות.
""")

st.markdown("""
🔗 קישורים להעמקה:
- [מדע – ויקיפדיה](https://he.wikipedia.org/wiki/מדע)
- [פיזיקה](https://he.wikipedia.org/wiki/פיזיקה)
- [כימיה](https://he.wikipedia.org/wiki/כימיה)
- [ביולוגיה](https://he.wikipedia.org/wiki/ביולוגיה)
""")
