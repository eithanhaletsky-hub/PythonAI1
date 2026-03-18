import streamlit as st
from utils import load_users, save_users

# ---- LOGIN CHECK ----
if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

st.set_page_config(layout="wide")

# ---- STYLE ----
st.markdown("""
<style>
.course-box{
    background:#f5f5f5;
    padding:20px;
    border-radius:15px;
    border:1px solid #ddd;
    margin-bottom:20px;
}
.locked{
    opacity:0.6;
}
.badge{
    background:#4CAF50;
    color:white;
    padding:5px 10px;
    border-radius:20px;
}
</style>
""", unsafe_allow_html=True)

# ---- LOAD USER ----
users = load_users()
user = users[st.session_state.username]

# initialize course progress if not exists
if "courses" not in user:
    user["courses"] = {
        "english": {
            "unlocked": True,
            "world": 1,
            "unit": 0,
            "completed": False
        }
    }
    save_users(users)

st.title("📚 קורסים")

st.write("ברוך הבא לעמוד הקורסים! כאן תוכל לבחור קורס, להתקדם, לאתגר את עצמך ולקבל XP.")

# -------------------------------
#        ENGLISH COURSE CARD
# -------------------------------
eng = user["courses"]["english"]

st.markdown('<div class="course-box">', unsafe_allow_html=True)

col1, col2 = st.columns([1,3])

with col1:
    st.image("https://i.imgur.com/g2ZC8oG.png", width=140)  # אפשר לשנות מאוחר יותר

with col2:
    st.subheader("🇬🇧 English Course – Learn & Grow")
    st.write("""
קורס אנגלית מלא, בנוי בשלבים (Worlds). הקורס משלב:
- דקדוק ברור וקל
- אוצר מילים שימושי לחיים
- תרגול חכם בסגנון משחק
- התקדמות לפי רמות
""")

    st.write(f"🎮 עולם נוכחי: **World {eng['world']}**")
    st.write(f"📈 יחידה נוכחית: **Unit {eng['unit'] + 1}**")

    if eng["completed"]:
        st.success("הקורס הושלם! ✔️")
    else:
        if st.button("🌍 English World 1"):
            st.switch_page("pages/english_world_1.py")

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# FUTURE COURSES (PLACEHOLDER)
# -------------------------------
st.subheader("🔒 קורסים שיגיעו בהמשך")
st.info("כאן תוכל בעתיד להוסיף קורסים כמו: מתמטיקה מתקדם, מדעים, שפות נוספות, ועוד!")
