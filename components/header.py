"""
header.py
---------
Reusable top header component. Can be used for custom top-navigation 
or global application alerts.
"""

import streamlit as st
import config

def render_header() -> None:
    """Renders a standard application header container."""
    with st.container():
        cols = st.columns([0.8, 0.2])
        with cols[0]:
            st.markdown(f"### 📊 {config.APP_NAME}")
        with cols[1]:
            st.markdown(f"**v{config.APP_VERSION}**")
        st.write("") # Padding