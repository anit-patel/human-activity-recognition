"""
page_title.py
-------------
Standardized component for rendering page headers.
Ensures consistency across all multi-page views.
"""

import streamlit as st

def render_page_title(title: str, subtitle: str = None) -> None:
    """
    Renders a unified page title with an optional subtitle and divider.
    
    Args:
        title (str): Main heading.
        subtitle (str, optional): Sub-heading description.
    """
    st.title(title)
    if subtitle:
        st.caption(subtitle)
    st.divider()