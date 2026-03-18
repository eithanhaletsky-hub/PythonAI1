import streamlit as st
from utils import load_users, save_users

# ---- LOGIN CHECK ----
if "logged" not in st.session_state or not st.session_state.logged:
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

if "username" not in st.session_state or st.session_state.username == "":
    st.warning("יש להתחבר כדי לצפות בדף זה")
    st.stop()

users = load_users()
user = users[st.session_state.username]

eng = user["courses"]["english"]

st.set_page_config(layout="wide")

st.title("Unit 1 – Basic Sentences")

st.write("""
ברוכים הבאים ליחידה הראשונה!  
כאן נלמד משפטים בסיסיים באנגלית, כמו:
- משפטים פשוטים
- הצגת עצמך
- משפטי שאלה ותשובה
""")

st.subheader("📚 חומר לימוד")
st.write("""
**משפט פשוט:**  
I am a student.  
You are my friend.  
She is happy.

**איך לשאול:**  
What is your name?  
Where do you live?  
How are you?

**מילים שימושיות:**  
I, you, he, she, it, we, they  
am, is, are  
""")

st.divider()

st.subheader("🧠 חידון קצר")

questions = [
    ("How do you say 'אני תלמיד' באנגלית?", ["I am a student", "You are a student", "He is a student"], 0),
    ("מהי הצורה הנכונה של 'to be' ל-'he'?", ["am", "is", "are"], 1),
    ("איך שואלים 'מה שמך?'", ["What is your name?", "Where is your name?", "Who is your name?"], 0),
    ("בחר את המשפט הנכון:", ["She are happy", "She is happy", "She am happy"], 1),
    ("מהי הצורה הנכונה ל-'we'?", ["is", "are", "am"], 1),
    ("איך אומרים 'אתה חבר שלי'?", ["You is my friend", "You are my friend", "You am my friend"], 1),
    ("איך אומרים 'היא בבית'?", ["She is at home", "She are at home", "She am at home"], 0),
    ("בחר את המילה הנכונה: I ___ a teacher.", ["is", "am", "are"], 1),
    ("איך אומרים 'הם שמחים'?", ["They is happy", "They am happy", "They are happy"], 2),
    ("מהי הצורה הנכונה של 'to be' ל-'it'?", ["is", "am", "are"], 0),
    ("איך שואלים 'איפה אתה גר?'", ["Where do you live?", "What do you live?", "Where you live?"], 0),
    ("איך אומרים 'אני בסדר'?", ["I am fine", "I is fine", "I are fine"], 0),
    ("בחר את המשפט הנכון:", ["We is happy", "We are happy", "We am happy"], 1),
    ("איך אומרים 'האם אתה תלמיד?'", ["Are you a student?", "Is you a student?", "Am you a student?"], 0),
    ("מהי הצורה הנכונה של 'to be' ל-'you'?", ["am", "is", "are"], 2),
    ("איך אומרים 'הוא בבית ספר'?", ["He is at school", "He am at school", "He are at school"], 0),
    ("איך אומרים 'אנחנו חברים'?", ["We are friends", "We is friends", "We am friends"], 0),
    ("איך שואלים 'איך אתה?'", ["How you are?", "How are you?", "How am you?"], 1),
    ("בחר את המשפט הנכון:", ["They am students", "They is students", "They are students"], 2),
    ("איך אומרים 'היא תלמידה'?", ["She is a student", "She are a student", "She am a student"], 0),
]

# ---- SESSION STATE ----
if "quiz_mistakes" not in st.session_state:
    st.session_state.quiz_mistakes = 0

if "score" not in st.session_state:
    st.session_state.score = 0

answers = {}
for i, (q, opts, _) in enumerate(questions):
    answers[i] = st.radio(f"{i+1}. {q}", opts, key=f"unit1_q{i}")

if st.button("סיום חידון"):
    score = 0
    total_mistakes = 0

    for i, (_, opts, correct_idx) in enumerate(questions):
        if answers.get(i) == opts[correct_idx]:
            score += 1
        else:
            total_mistakes += 1

    st.session_state.score = score
    st.session_state.quiz_mistakes += total_mistakes

    if st.session_state.quiz_mistakes >= 3:
        st.session_state.quiz_mistakes = 0
        st.error("טעית 3 פעמים בסך הכל, יש להתחיל את החידון מחדש.")
    else:
        users = load_users()
        user = users[st.session_state.username]

        user["stats"]["xp"] += score * 15
        save_users(users)

        st.success(f"תוצאה: {score} מתוך {len(questions)}")
        st.info(f"סה\"כ טעויות מצטברות: {st.session_state.quiz_mistakes} מתוך 3")

st.divider()

if st.button("⬅️ חזרה ל-World 1"):
    st.switch_page("pages/english_world_1.py")

# ---- SUCCESS CONDITION ----
if st.session_state.score == len(questions):
    st.success("🎉 סיימת את Unit 1 בהצלחה! נפתח לך Unit 2")

    users = load_users()
    user = users[st.session_state.username]

    if user["courses"]["english"]["unit"] < 1:
        user["courses"]["english"]["unit"] = 1

    save_users(users)

    st.info("🔓 עכשיו Unit 2 פתוח עבורך! חזור ל-World 1 כדי לראות.")

