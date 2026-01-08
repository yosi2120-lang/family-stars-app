# -*- coding: utf-8 -*-
"""
Created on Thu Jan  8 00:12:06 2026

@author: yosi-b
"""

# -*- coding: utf-8 -*-
"""
בנק המעשים הטובים - אפליקציה משפחתית
"""

import streamlit as st
import pandas as pd
import requests
from datetime import datetime
import urllib3

# השבתת אזהרות SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- הגדרות קישורים ---
SHEET_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vQRyagK1oU7ey9mBrzdlxMUevyWpjiDV9i8X4wF_vPL2uHHtYp-ek6nbAX8r-4SsjkMPADHb9KZmn42/pub?gid=1903554605&single=true&output=csv"
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfwmvs1KzTBCsS5jO84WE8Qbukux7ftQonhH7nKb0W3uPsGDA/formResponse"

# --- קריאה מה-cache ---
@st.cache_data(ttl=5)
def load_data():
    try:
        response = requests.get(SHEET_CSV_URL, verify=False, timeout=10)
        response.encoding = 'utf-8'
        from io import StringIO
        df = pd.read_csv(StringIO(response.text))
        return df
    except Exception as e:
        return pd.DataFrame(columns=["Timestamp", "מעשה טוב", "ניקוד", "סטטוס", "משתמש"])

def submit_to_google_form(action_name, points_value, username):
    """שליחת נתונים לטופס Google"""
    payload = {
        "entry.1400190793": action_name,
        "entry.1863580938": str(points_value),
        "entry.116900550": "אושר",
        "entry.1306953436": username
    }
    
    try:
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        r = requests.post(FORM_URL, data=payload, headers=headers, verify=False, timeout=10, allow_redirects=False)
        
        if r.status_code in [200, 302, 303]:
            load_data.clear()
            return True
        else:
            return False
    except:
        return False

# --- עיצוב ---
st.set_page_config(
    page_title="בנק הכוכבים",
    page_icon="⭐",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# אתחול session state
if 'current_user' not in st.session_state:
    st.session_state.current_user = None
if 'current_screen' not in st.session_state:
    st.session_state.current_screen = "home"

# מסך בחירת משתמש
if st.session_state.current_user is None:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(135deg, #e0e7ff 0%, #f5f3ff 100%);
        }
        h1 {
            color: #4f46e5;
            text-align: center;
            font-size: 2.5rem !important;
            margin-top: 3rem;
            margin-bottom: 2rem;
        }
        div.stButton > button {
            width: 100%;
            height: 100px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 1.5rem;
            margin: 0.8rem 0;
            border: none;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            background: white;
            color: #4f46e5;
            transition: all 0.3s ease;
        }
        div.stButton > button:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.15);
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.title("⭐ בחרו את שמכם")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👦 אדם", key="user1"):
            st.session_state.current_user = "אדם"
            st.rerun()
        if st.button("👦 יוסי", key="user3"):
            st.session_state.current_user = "יוסי"
            st.rerun()
    with col2:
        if st.button("👧 נגה", key="user2"):
            st.session_state.current_user = "נגה"
            st.rerun()
        if st.button("👧 דקלה", key="user4"):
            st.session_state.current_user = "דקלה"
            st.rerun()
    
    st.stop()

# עיצוב כללי
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .stApp {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
    }
    
    .main .block-container {
        padding: 0.5rem 1rem 5rem 1rem;
        max-width: 500px;
    }
    
    h1 {
        color: #495057;
        text-align: center;
        font-size: 2rem !important;
        margin: 1rem 0;
    }
    
    h2 {
        color: #6c757d;
        text-align: center;
        font-size: 1.6rem !important;
        margin: 1rem 0 1.5rem 0;
    }
    
    /* מטריקות */
    div[data-testid="stMetric"] {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        text-align: center;
        border: 1px solid #e9ecef;
    }
    
    div[data-testid="stMetricValue"] {
        font-size: 4rem !important;
        color: #4f46e5;
        font-weight: bold;
    }
    
    div[data-testid="stMetricLabel"] {
        font-size: 1.2rem !important;
        color: #6c757d;
        font-weight: 600;
    }
    
    /* כפתורים רגילים */
    div.stButton > button {
        width: 100%;
        height: 70px;
        border-radius: 15px;
        font-weight: 600;
        font-size: 1.1rem;
        margin: 0.5rem 0;
        border: 1px solid #dee2e6;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        transition: all 0.2s ease;
        background: white;
        color: #495057;
    }
    
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.12);
        border-color: #4f46e5;
        color: #4f46e5;
    }
    
    /* כפתורי פרסים */
    .reward-btn div.stButton > button {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: white;
        border: none;
        height: 75px;
    }
    
    .reward-btn div.stButton > button:hover {
        background: linear-gradient(135deg, #4338ca 0%, #6d28d9 100%);
    }
    
    /* הודעות */
    .stSuccess {
        background: #d1fae5;
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid #10b981;
    }
    
    .stError {
        background: #fee2e2;
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid #ef4444;
    }
    
    /* הסתרת כפתורי ניווט רגילים והפיכתם לתפריט תחתון */
    [data-testid="column"]:has(button[kind="secondary"]) {
        position: fixed !important;
        bottom: 0 !important;
        left: 0 !important;
        right: 0 !important;
        background: white !important;
        box-shadow: 0 -2px 10px rgba(0,0,0,0.1) !important;
        padding: 0.8rem 0.5rem !important;
        z-index: 1000 !important;
        border-top: 1px solid #e9ecef !important;
        display: flex !important;
        justify-content: space-around !important;
        margin: 0 !important;
        width: 100% !important;
    }
    
    /* עיצוב כפתורי הניווט */
    [data-testid="column"]:has(button[kind="secondary"]) button {
        background: none !important;
        border: none !important;
        color: #6c757d !important;
        font-size: 0.75rem !important;
        padding: 0.5rem 1rem !important;
        height: auto !important;
        box-shadow: none !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        gap: 0.2rem !important;
    }
    
    [data-testid="column"]:has(button[kind="secondary"]) button:hover {
        color: #4f46e5 !important;
        background: none !important;
        transform: none !important;
        box-shadow: none !important;
    }
    
    /* ריווח לתוכן מעל התפריט */
    .content-wrapper {
        padding-bottom: 6rem;
    }
    
    @media (max-width: 640px) {
        h1 {font-size: 1.8rem !important;}
        h2 {font-size: 1.4rem !important;}
        div.stButton > button {height: 65px; font-size: 1rem;}
    }
    </style>
    """, unsafe_allow_html=True)

# טעינת נתונים
df = load_data()
current_username = st.session_state.current_user

# סינון לפי משתמש וחישוב נקודות
if len(df) > 0:
    user_col = None
    for col in ["משתמש", "User", "שם", df.columns[4] if len(df.columns) > 4 else None]:
        if col and col in df.columns:
            user_col = col
            break
    
    if user_col:
        df_user = df[df[user_col].astype(str).str.strip() == current_username]
    else:
        df_user = df
else:
    df_user = df

if len(df_user) > 0 and len(df_user.columns) >= 4:
    try:
        df_user = df_user.copy()
        df_user[df_user.columns[3]] = df_user[df_user.columns[3]].astype(str).str.strip()
        df_user[df_user.columns[2]] = pd.to_numeric(df_user[df_user.columns[2]], errors='coerce').fillna(0)
        
        current_points = df_user[df_user[df_user.columns[3]] == "אושר"][df_user.columns[2]].sum()
        pending_points = df_user[df_user[df_user.columns[3]] == "ממתין"][df_user.columns[2]].sum()
    except:
        current_points = 0
        pending_points = 0
else:
    current_points = 0
    pending_points = 0

# --- מסך בית ---
if st.session_state.current_screen == "home":
    st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)
    
    st.title(f"👋 שלום {current_username}!")
    
    st.write("")
    
    # ניקוד מרכזי
    col1, col2 = st.columns(2)
    with col1:
        st.metric("⭐ הכוכבים שלי", int(current_points))
    with col2:
        st.metric("⏳ ממתינים", int(pending_points))
    
    st.write("")
    st.write("")
    
    # היסטוריה אחרונה
    st.subheader("📜 הפעילות האחרונה שלי")
    
    if len(df_user) > 0 and len(df_user.columns) >= 4:
        try:
            recent = df_user.tail(7).sort_values(df_user.columns[0], ascending=False)
            for idx, row in recent.iterrows():
                status = str(row[df_user.columns[3]]).strip()
                status_emoji = "✅" if status == "אושר" else "⏳"
                points_val = float(row[df_user.columns[2]])
                points_sign = "+" if points_val > 0 else ""
                
                # תיבה יפה לכל פעולה
                color = "#d1fae5" if status == "אושר" else "#fef3c7"
                st.markdown(f"""
                <div style='background: {color}; padding: 0.8rem; border-radius: 12px; margin: 0.5rem 0; 
                            border-left: 4px solid {"#10b981" if status == "אושר" else "#f59e0b"};'>
                    <div style='font-size: 1.1rem;'>{status_emoji} {row[df_user.columns[1]]}</div>
                    <div style='font-size: 0.9rem; color: #6c757d; margin-top: 0.3rem;'>{points_sign}{points_val} ⭐</div>
                </div>
                """, unsafe_allow_html=True)
        except:
            st.info("עדיין אין פעילות")
    else:
        st.info("התחל לצבור כוכבים! 💪")
    
    # כפתור החלפת משתמש
    st.write("")
    st.write("")
    if st.button("🔄 החלף משתמש", key="switch"):
        st.session_state.current_user = None
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# --- מסך מעשים טובים ---
elif st.session_state.current_screen == "actions":
    st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)
    
    st.title("✨ מעשים טובים")
    
    actions = {
        "פינוי כלים 🍽️": 5,
        "איסוף צעצועים 🧸": 5,
        "התארגנות בוקר עצמאית ☀️": 10,
        "עזרה בכביסה 🧺": 8,
        "עזרה לאחים 👥": 10,
        "קריאה 📚": 7,
        "תרגול כלי נגינה 🎸": 10,
        "עזרה בבישול ארוחת שישי משפחתית 👨‍🍳": 8,
        "סידור חדר 🛏️": 15,
        "טיפול בחיות הבית (מים,אוכל, ניקוי ארגז חול) 😺🐶": 10,
        "הכנת שיעורי בית 📝": 15,
        "אכילה בריאה 🥗": 5,
        "צחצוח שיניים 🪥": 3,
        "יצירתיות 🎨": 8,
        "עזרה בקניות 🛒": 6
    }
    
    cols = st.columns(2)
    for idx, (name, pts) in enumerate(actions.items()):
        with cols[idx % 2]:
            if st.button(f"{name}\n+{pts} ⭐", key=f"action_{name}"):
                if submit_to_google_form(name, pts, current_username):
                    st.success(f"כל הכבוד! +{pts} כוכבים! 🎉")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("שגיאה בשליחה")
    
    st.markdown('</div>', unsafe_allow_html=True)

# --- מסך פרסים ---
elif st.session_state.current_screen == "rewards":
    st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)
    
    st.title("🎁 חנות הפרסים")
    
    # הצגת יתרה בראש
    st.markdown(f"""
    <div style='background: white; padding: 1rem; border-radius: 15px; text-align: center; 
                margin-bottom: 1.5rem; box-shadow: 0 2px 8px rgba(0,0,0,0.08);'>
        <div style='font-size: 0.9rem; color: #6c757d;'>היתרה שלך</div>
        <div style='font-size: 2.5rem; color: #4f46e5; font-weight: bold;'>{int(current_points)} ⭐</div>
    </div>
    """, unsafe_allow_html=True)
    
    rewards = {
        "ממתק קטן 🍬": 10,
        "קינוח מיוחד 🍰": 25,
        "חצי שעה מסך 📱": 50,
        "שעה מסך 📺": 80,
        "זמן איכות עם הורים 🎨": 60,
        "ערב סרט 🍿": 70,
        "רכיבה על אופניים 🍿": 80,
        "משחק משפחתי 🎲": 40,
        "משחק דמקה/שחמט ♟": 30,
                "משחק עם כדור (כדורגל/מסירות) ⚽": 40,
        "מסאז' 🍬": 70,
        "טיול קטן 🚗": 100,
        "ארוחה במסעדה 🍕": 150,
        "צעצוע קטן 🧸": 120,
        "ספר חדש 📕": 80,
        "יום כיף 🎢": 200,
        "הפתעה מיוחדת 🎉": 150
    }
    
    cols = st.columns(2)
    for idx, (rew, cost) in enumerate(rewards.items()):
        with cols[idx % 2]:
            st.markdown('<div class="reward-btn">', unsafe_allow_html=True)
            can_afford = current_points >= cost
            button_text = f"{rew}\n{cost} ⭐"
            
            if st.button(button_text, key=f"reward_{rew}", disabled=not can_afford):
                if submit_to_google_form(f"🎁 {rew}", -cost, current_username):
                    st.snow()
                    st.success(f"🎊 יש! קיבלת {rew}!")
                    st.rerun()
                else:
                    st.error("שגיאה")
            
            if not can_afford:
                st.caption(f"חסרים {int(cost - current_points)} ⭐")
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# כפתורי ניווט תחתון
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("🏠\nבית", key="nav_home", type="secondary", use_container_width=True):
        st.session_state.current_screen = "home"
        st.rerun()
with col2:
    if st.button("✨\nמעשים_טובים", key="nav_actions", type="secondary", use_container_width=True):
        st.session_state.current_screen = "actions"
        st.rerun()
with col3:
    if st.button("🎁\nפרסים", key="nav_rewards", type="secondary", use_container_width=True):
        st.session_state.current_screen = "rewards"
        st.rerun()
