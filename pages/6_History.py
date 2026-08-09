"""
6_History.py
------------
Mock system logs and timeline tracking using native Streamlit containers.
"""

import streamlit as st
from utils.page_config import setup_page
from components.page_title import render_page_title
from components.footer import render_footer
from datetime import datetime, timedelta

setup_page("History")
render_page_title("System History & Logs", "Recent activity audit trail.")

st.subheader("Application Timeline")

# Mock timeline items
timeline_events = [
    {"time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "event": "User 'Admin' updated profile preferences.", "status": "info"},
    {"time": (datetime.now() - timedelta(minutes=15)).strftime("%Y-%m-%d %H:%M:%S"), "event": "Generated Weekly Excel Report.", "status": "success"},
    {"time": (datetime.now() - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M:%S"), "event": "Warning: Mock Model Accuracy dropped below 80%.", "status": "warning"},
    {"time": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S"), "event": "Application Initialized - Phase 1 Architecture loaded.", "status": "info"}
]

# Rendering timeline logs
for log in timeline_events:
    with st.container(border=True):
        cols = st.columns([0.2, 0.8])
        with cols[0]:
            st.caption(log['time'])
        with cols[1]:
            if log['status'] == "success":
                st.success(log['event'], icon="✅")
            elif log['status'] == "warning":
                st.warning(log['event'], icon="⚠️")
            else:
                st.info(log['event'], icon="ℹ️")

render_footer()