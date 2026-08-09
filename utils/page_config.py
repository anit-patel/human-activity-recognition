"""
page_config.py
--------------
Ensures that `st.set_page_config()` is applied consistently across all pages.
We define it here so that the configuration payload relies on config.py,
preventing duplicate hardcoded strings across the pages/ directory.
"""

import streamlit as st
import config

def setup_page(page_title: str) -> None:
    """
    Configures the Streamlit page layout and metadata.
    Must be called at the very top of every entry point/page script.
    
    Args:
        page_title (str): The specific title for the current page.
    """
    st.set_page_config(
        page_title=f"{config.PAGE_TITLE_PREFIX}{page_title}",
        page_icon=config.PAGE_ICON,
        layout=config.LAYOUT_STYLE,
        initial_sidebar_state=config.SIDEBAR_STATE
    )