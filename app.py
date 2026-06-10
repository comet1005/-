import streamlit as st
from streamlit_calendar import calendar
import datetime

# 1. 전자칠판용 꽉 찬 화면 설정
st.set_page_config(layout="wide", page_title="우리반 달력 알림판")

st.title("📅 우리 반 월간 일정표")

# 2. 일정 데이터 저장소 초기화 (세션 활용)
if "events" not in st.session_state:
    st.session_state["events"] = [
        {"title": "개학식 🎉", "start": "2026-03-02", "end": "2026-03-02", "color": "#FF6B6B"},
        {"title": "우리 반 대청소 🧹", "start": "2026-03-15", "end": "2026-03-15", "color": "#4D96FF"}
    ]

# 화면 분할
col1, col2 = st.columns([3, 1])

with col1:
    calendar_options = {
        "initialView": "dayGridMonth",
        "headerToolbar": {
            "left": "prev,next today",
            "center": "title",
            "right": ""
        },
        "locale": "ko"
    }
    calendar(events=st.session_state["events"], options=calendar_options)

with col2:
    st.subheader("🛠️ 일정 관리")
    with st.form("add_event_form", clear_on_submit=True):
        event_title = st.text_input("일정 내용")
        event_date = st.date_input("날짜", datetime.date.today())
        submit_button = st.form_submit_button("달력에 추가 🚀")
        
        if submit_button and event_title:
            new_event = {
                "title": event_title,
                "start": str(event_date),
                "end": str(event_date),
                "color": "#4D96FF"
            }
            st.session_state["events"].append(new_event)
            st.rerun()

    st.write("---")
    st.caption("지울 일정을 선택하세요:")
    if st.session_state["events"]:
        for i, ev in enumerate(st.session_state["events"]):
            if st.button(f"❌ [{ev['start']}] {ev['title']}", key=f"del_{i}"):
                st.session_state["events"].pop(i)
                st.rerun()
    else:
        st.write("등록된 일정이 없습니다.")