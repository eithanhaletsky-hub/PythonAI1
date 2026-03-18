import streamlit as st

if not st.session_state.get("logged", False):
    st.warning("יש להתחבר")
    st.stop()

st.title("📜 היסטוריה")

if st.button("🏺 היסטוריה עתיקה"):
    st.switch_page("pages/history_ancient.py")

if st.button("🏰 ימי הביניים"):
    st.switch_page("pages/history_middle.py")

if st.button("🌍 היסטוריה מודרנית"):
    st.switch_page("pages/history_modern.py")

st.subheader("📜 סיכום כללי – היסטוריה")

st.write("""
היסטוריה עוסקת בלימוד העבר של האנושות – אנשים, תרבויות, מלחמות ומהפכות.
באמצעותה אנו מבינים כיצד נוצר העולם שבו אנו חיים היום.

ההיסטוריה מחולקת לתקופות כגון העת העתיקה, ימי הביניים והעת החדשה.
כל תקופה מתאפיינת בשינויים פוליטיים, חברתיים וטכנולוגיים.

אירועים היסטוריים משפיעים על זהות לאומית, גבולות מדיניים ותרבות.
לימוד ההיסטוריה מסייע בהבנת טעויות העבר.

היסטוריה אינה רק תאריכים – אלא סיפורים, דמויות ורעיונות.
""")

st.markdown("""
🔗 קישורים:
- [העת העתיקה](https://he.wikipedia.org/wiki/העת_העתיקה)
- [מלחמת העולם השנייה](https://he.wikipedia.org/wiki/מלחמת_העולם_השנייה)
- [נפוליאון בונפרטה](https://he.wikipedia.org/wiki/נפוליאון_בונפרטה)
""")
