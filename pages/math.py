import streamlit as st

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()


st.set_page_config(page_title="מתמטיקה", layout="wide")
st.title("📘 מתמטיקה")

st.write("""
כאן תלמד:
- אלגברה
- גאומטריה
- חזקות
- אחוזים
- שברים
- טריגונומטריה
- סטטיסטיקה
- סדרות
- חשבון אינטגרלי
""")

col1, col2 = st.columns(2)

with col1:
    if st.button("אלגברה"):
        st.switch_page("pages/algebra.py")
    if st.button("גאומטריה"):
        st.switch_page("pages/geometry.py")
    if st.button("טריגונומטריה"):
        st.switch_page("pages/trigonometry.py")
    if st.button("סטטיסטיקה"):
        st.switch_page("pages/statistics.py")

with col2:
    if st.button("חזקות"):
        st.switch_page("pages/powers.py")
    if st.button("אחוזים"):
        st.switch_page("pages/percents.py")
    if st.button("שברים"):
        st.switch_page("pages/fractions.py")
    if st.button("סדרות"):
        st.switch_page("pages/sequences.py")
    if st.button("חשבון אינטגרלי"):
        st.switch_page("pages/calculus_integral.py")

st.subheader("📘 סיכום כללי – מתמטיקה")

st.write("""
מתמטיקה היא שפה אוניברסלית המשמשת לתיאור כמויות, מבנים, קשרים ושינויים.
היא מהווה בסיס לחשיבה לוגית, פתרון בעיות ופיתוח טכנולוגי.

במתמטיקה קיימים תחומים רבים כגון אלגברה, גאומטריה, הסתברות וסטטיסטיקה.
כל תחום מתמקד בסוג אחר של בעיות ודרכי פתרון.

מתמטיקה משמשת אותנו בחיי היום־יום: כסף, זמן, מדידות, מחשבים והנדסה.
גם מדעים כמו פיזיקה, כימיה ומדעי המחשב מבוססים עליה.

למידת מתמטיקה מפתחת דיוק, סבלנות וחשיבה ביקורתית – כלים חשובים לכל תחום.
""")

st.markdown("""
🔗 קישורים להעמקה:
- [אלגברה – ויקיפדיה](https://he.wikipedia.org/wiki/אלגברה)
- [גאומטריה](https://he.wikipedia.org/wiki/גאומטריה)
- [מתמטיקה](https://he.wikipedia.org/wiki/מתמטיקה)
""")
