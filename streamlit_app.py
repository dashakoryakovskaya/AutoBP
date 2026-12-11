from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Домашний интернет · Дашборд поддержки",
    layout="wide",
)

dashboard = Path(__file__).with_name("dashboard.html")
st.iframe(dashboard.read_text(encoding="utf-8"), height="content")
