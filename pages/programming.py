import streamlit as st

if not st.session_state.get("logged", False):
    st.warning("יש להתחבר")
    st.stop()

st.title("💻 תכנות")

if st.button("👶 יסודות תכנות"):
    st.switch_page("pages/programming_basics.py")

if st.button("🐍 Python"):
    st.switch_page("pages/programming_python.py")

if st.button("🧠 לוגיקה"):
    st.switch_page("pages/programming_logic.py")

st.subheader("💻 סיכום כללי – תכנות")

st.write("""
תכנות הוא היכולת לתת הוראות למחשב כדי לבצע פעולות.
הוא הבסיס לאתרים, אפליקציות, משחקים ותוכנות.

קיימות שפות תכנות רבות כמו Python, JavaScript ו־C++.
כל שפה מתאימה לסוגים שונים של פרויקטים.

תכנות מפתח חשיבה לוגית, פתרון בעיות ויצירתיות.
זהו אחד התחומים המבוקשים ביותר בעולם.

כל מתכנת מתחיל מטעויות – וזה חלק טבעי מהלמידה.
""")

st.markdown("""
🔗 קישורים:
- [Python](https://he.wikipedia.org/wiki/Python)
- [תכנות](https://he.wikipedia.org/wiki/תכנות)
- [אלגוריתם](https://he.wikipedia.org/wiki/אלגוריתם)
""")
