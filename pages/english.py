import streamlit as st

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()


st.set_page_config(page_title="אנגלית", layout="wide")
st.title("🇬🇧 אנגלית")

if st.button("Grammar – דקדוק"):
    st.switch_page("pages/grammar.py")

if st.button("Vocabulary – אוצר מילים"):
    st.switch_page("pages/vocabulary.py")

st.subheader("🇬🇧 סיכום כללי – אנגלית")

st.write("""
אנגלית היא אחת השפות המדוברות והחשובות בעולם.
היא משמשת לתקשורת בינלאומית, לימודים, טכנולוגיה ועסקים.

השפה האנגלית כוללת דקדוק, אוצר מילים, קריאה, כתיבה והבנת הנשמע.
כל תחום מחזק יכולת אחרת של השפה.

שליטה באנגלית פותחת דלתות לאתרים, ספרים, סרטים ולמידה עצמאית.
רוב התוכן הדיגיטלי בעולם כתוב באנגלית.

למידה עקבית ותרגול יומיומי הם המפתח לשליטה בשפה.
""")

st.markdown("""
🔗 קישורים:
- [English grammar](https://en.wikipedia.org/wiki/English_grammar)
- [English vocabulary](https://en.wikipedia.org/wiki/Vocabulary)
- [English language](https://en.wikipedia.org/wiki/English_language)
""")
