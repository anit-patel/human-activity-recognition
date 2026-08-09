"""
footer.py
---------
Standardized footer for the bottom of pages.
"""

import streamlit as st
import config

def render_footer() -> None:
    """Renders the application footer at the bottom of the page."""
    st.divider()
    st.markdown(
        f"<div style='text-align: center; color: gray; font-size: 0.8rem;'>"
        f"&copy; 2026 {config.DEVELOPER_NAME}. All rights reserved.<br>"
        f"Version {config.APP_VERSION} | Built with Streamlit"
        f"</div>",
        unsafe_allow_html=True
    )