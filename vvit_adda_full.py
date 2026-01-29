import streamlit as st
import pandas as pd
from datetime import date
from gtts import gTTS
import io

st.set_page_config(layout="wide", page_icon="🏫")

# VVIP Theme
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #4a90e2 0%, #7b68ee 100%); }
.stTabs [data-baseweb="tab"] { font-weight: bold; font-size: 18px; }
</style>
""", unsafe_allow_html=True)

# Header
col1, col2, col3 = st.columns([1,4,1])
with col1: st.markdown("🏫")
with col2: 
    st.title("**VVIT ADDA**")
    st.markdown("*Vidya Vihar Institute - Purnea | BEU Affiliated*")
with col3: 
    dark = st.toggle("🌙 Dark Mode", key="dark")

# 6 Main Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🤖 ChatBot", "📢 Notices", "🗓️ Calendar", 
    "📚 Syllabus", "🚨 Emergency", "🏫 Campus"
])

# TAB 1: VOICE CHATBOT
with tab1:
    st.header("🤖 VVIP Voice Assistant")
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    
    q = st.chat_input("result, fees, PYQ, exam date...")
    if q:
        st.session_state.messages.append({"role": "user", "content": q})
        with st.chat_message("user"): st.markdown(q)
        
        # VVIP Responses
        lower = q.lower()
        if "result" in lower: resp = "**Results**: results.beup.ac.in"
        elif "fees" in lower: resp = "**1st Yr Fees**: ₹1,02,200\n**Hostel**: ₹60,000"
        elif "pyq" in lower: resp = "**PYQ**: Tab 4 → CSE Syllabus"
        elif "exam" in lower: resp = "**Forms**: 13-15 Jan 2026 → Tab 2"
        else: resp = "**Try**: result, fees, PYQ, exam date, hostel"
        
        st.session_state.messages.append({"role": "assistant", "content": resp})
        with st.chat_message("assistant"): 
            st.markdown(resp)

# TAB 2: NOTICES
with tab2:
    st.header("📢 Latest VVIP Notices")
    col1, col2 = st.columns(2)
    with col1:
        st.error("🚨 **Exam Forms**")
        st.info("13-15 Jan 2026")
    with col2:
        st.warning("📅 **Internal Exams**")
        st.info("9-14 Feb 2026")

# TAB 3: CALENDAR
with tab3:
    st.header("🗓️ Academic Calendar")
    cal = pd.DataFrame({
        "Event": ["Exam Forms", "Internals", "Semester End"],
        "Date": ["13-15 Jan", "9-14 Feb", "30 Jun 2026"]
    })
    st.dataframe(cal)

# TAB 4: SYLLABUS
with tab4:
    st.header("📚 CSE Syllabus + PYQ")
    syllabus = pd.DataFrame({
        "Semester": ["1", "2", "3", "4"],
        "Key Subjects": ["PPS, Math", "Python, Web", "DSA, OOP", "OS, DBMS"]
    })
    st.dataframe(syllabus)

# TAB 5: EMERGENCY
with tab5:
    st.header("🚨 VVIP Emergency")
    col1, col2 = st.columns(2)
    with col1: st.error("**College**: 7781005263")
    with col2: st.warning("**Security**: 7781005264")

# TAB 6: CAMPUS
with tab6:
    st.header("🏫 VVIP Campus Gallery")
    st.image("https://via.placeholder.com/800x400/4a90e2/ffffff?text=VVIT+Purnea+Campus")

st.markdown("---")
st.caption("🏫 **VVIT ADDA** | BEU Affiliated | Made for VVIP Students")
