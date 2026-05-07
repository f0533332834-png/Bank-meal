import streamlit as st
import pandas as pd
import datetime

# הגדרות דף
st.set_page_config(page_title="BankHealth - תזונה לעובדי הבנק", layout="wide")

# --- כותרת ועיצוב ---
st.title("🏦 BankHealth - מנצחים בתזונה")
st.subheader("ניהול תזונה חכם וקהילתי לעובדי הבנק")

# --- ניהול דאטה (מדמה מסד נתונים) ---
if 'users_db' not in st.session_state:
    st.session_state.users_db = pd.DataFrame(columns=['שם', 'גיל', 'מטרה', 'ניקוד בריאות'])
    # נתוני דוגמה לחברים מהבנק
    st.session_state.users_db = pd.concat([st.session_state.users_db, pd.DataFrame([
        {'שם': 'משה מההשקעות', 'גיל': 42, 'מטרה': 'ירידה במשקל', 'ניקוד בריאות': 85},
        {'שם': 'מיכל משכנתאות', 'גיל': 35, 'מטרה': 'אורח חיים בריא', 'ניקוד בריאות': 92},
        {'שם': 'דני טכנולוגיה', 'גיל': 29, 'מטרה': 'כושר', 'ניקוד בריאות': 78}
    ])], ignore_index=True)

# --- תפריט צד: פרופיל משתמש ---
with st.sidebar:
    st.header("👤 הפרופיל שלי")
    name = st.text_input("שם מלא", "אבי")
    age = st.number_input("גיל", 18, 120, 30)
    height = st.number_input("גובה (ס''מ)", 100, 250, 175)
    weight = st.number_input("משקל (ק''ג)", 30, 200, 80)
    goal = st.selectbox("מטרה", ["ירידה במשקל", "חיטוב וכושר", "שמירה על אורח חיים בריא"])
    
    if st.button("עדכן פרופיל"):
        st.success("הפרופיל עודכן בהצלחה!")

# --- מסך ראשי: הזנת ארוחה ---
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🥗 מה אכלת עכשיו?")
    meal_type = st.radio("ארוחה:", ["בוקר", "צהריים", "ערב", "נשנוש"], horizontal=True)
    
    input_method = st.radio("איך להזין?", ["טקסט", "צילום מנה"])
    
    if input_method == "טקסט":
        meal_desc = st.text_area("תאר את המנה שלך:", placeholder="למשל: סלט חסה עם עוף וטחינה...")
    else:
        meal_img = st.file_uploader("צלם או העלה תמונה של המנה", type=['jpg', 'png', 'jpeg'])
        if meal_img:
            st.image(meal_img, caption="המנה שלך", width=300)

    if st.button("נתח מנה והוסף ליומן"):
        with st.spinner("מנתח ערכים תזונתיים..."):
            # כאן מתבצע הניתוח (בגרסה המלאה נחבר ל-Gemini API)
            st.info(f"ניתוח משוער ל{meal_type}: 450 קלוריות, 30ג' חלבון, 15ג' שומן.")
            st.success("הארוחה נוספה! הניקוד שלך עלה ב-5 נקודות.")

# --- המלצות ותחזית ---
st.divider()
st.header("💡 המלצה להמשך היום")
st.write("מכיוון שאכלת ארוחת צהריים עשירה בחלבון, מומלץ לסגור את היום עם ארוחת ערב קלה: **מרק עדשים או יוגורט עם פרי.**")

# --- הלוח החברתי (הדירוג) ---
with col2:
    st.header("🏆 טבלת המובילים בבנק")
    sorted_db = st.session_state.users_db.sort_values(by='ניקוד בריאות', ascending=False)
    st.table(sorted_db[['שם', 'ניקוד בריאות']])
    
    st.subheader("🤝 ארוחה משותפת")
    st.write("למשה מההשקעות יש תפריט דומה לשלך. אולי תצאו לארוחת צהריים בריאה יחד?")
    if st.button("שלח הצעה למשה"):
        st.toast("הצעה נשלחה למשה!")

