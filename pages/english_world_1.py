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
.box{
    background:#f5f5f5;
    padding:20px;
    border-radius:15px;
    border:1px solid #ddd;
    margin-bottom:20px;
}
.locked{
    opacity:0.5;
}
.unit-btn{
    font-size:18px;
}
</style>
""", unsafe_allow_html=True)

# ---- LOAD USER ----
users = load_users()
user = users[st.session_state.username]

if "courses" not in user:
    user["courses"] = {}

if "english" not in user["courses"]:
    user["courses"]["english"] = {
        "unlocked": True,
        "world": 1,
        "unit": 0,
        "completed": False
    }

eng = user["courses"]["english"]

# ---------- WORLD DATA ----------
WORLD_TITLE = "🌍 English Course – World 1"
DESCRIPTION = """
ברוך הבא ל־World 1!  
כאן מתחילים את הבסיס של האנגלית – דקדוק, משפטים, אוצר מילים ושאלות.
"""

UNITS = [
    "Unit 1 – Basic Sentences",
    "Unit 2 – Present Simple",
    "Unit 3 – Daily Vocabulary",
    "Unit 4 – Questions",
    "Boss Challenge"
]

########################################
#               UI
########################################
st.title(WORLD_TITLE)
st.info(DESCRIPTION)

st.subheader("🎮 התקדמות:")
st.write(f"World: **1**")
st.write(f"Unit: **{eng['unit'] + 1}/{len(UNITS)}**")

st.divider()

########################################
#            UNITS DISPLAY
########################################
for i, name in enumerate(UNITS):
    locked = i > eng["unit"]

    if locked:
        st.markdown(f"""
        <div class="box locked">
        <h4>{name}</h4>
        🔒 נעול – צריך להשלים את היחידה הקודמת
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown('<div class="box">', unsafe_allow_html=True)
        st.subheader(name)

        if i == 0:
            if st.button("▶️ התחלת Unit 1 – Basic Sentences"):
                st.session_state.current_unit = 0
                st.switch_page("pages/english_unit_1.py")

        if i == 1:
            if st.button("▶️ התחלת Unit 2 – Present Simple"):
                st.session_state.current_unit = 1
                st.switch_page("pages/english_unit_2.py")

        # אפשר להוסיף כאן יחידות 3–Boss Challenge בהמשך

        st.markdown('</div>', unsafe_allow_html=True)

########################################
#  חזרה
########################################
st.divider()
if st.button("⬅️ חזרה לקורסים"):
    st.switch_page("pages/courses.py")
