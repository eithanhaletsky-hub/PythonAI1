import streamlit as st

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(page_title="מיומנויות כלליות", layout="wide")
st.title("🛠️ מיומנויות כלליות")

st.write("""
כאן תלמדו מיומנויות חשובות לפיתוח אישי ולמידה אפקטיבית:
- חשיבה ביקורתית
- פתרון בעיות
- ניהול זמן
- טכניקות למידה
""")

col1, col2 = st.columns(2)

with col1:
    if st.button("חשיבה ביקורתית"):
        st.switch_page("pages/critical_thinking.py")
    if st.button("פתרון בעיות"):
        st.switch_page("pages/problem_solving.py")

with col2:
    if st.button("ניהול זמן"):
        st.switch_page("pages/time_management.py")
    if st.button("טכניקות למידה"):
        st.switch_page("pages/study_techniques.py")

st.subheader("📘 סיכום כללי – מיומנויות כלליות")

st.write("""
מיומנויות כלליות הן כלים המאפשרים למידה יעילה, חשיבה עצמאית ויכולת להתמודד עם אתגרים.  
פיתוח מיומנויות אלו משפר את היכולת להצליח בלימודים ובעבודה, ומשפיע על איכות החיים.
""")

st.markdown("""
🔗 קישורים להעמקה:
- [חשיבה ביקורתית – ויקיפדיה](https://he.wikipedia.org/wiki/חשיבה_ביקורתית)
- [פתרון בעיות – ויקיפדיה](https://he.wikipedia.org/wiki/פתרון_בעיות)
- [ניהול זמן – ויקיפדיה](https://he.wikipedia.org/wiki/ניהול_זמן)
- [למידה – ויקיפדיה](https://he.wikipedia.org/wiki/למידה)
""")
