"""
info_card.py
------------
Reusable UI for displaying chunked information using expanders or containers.
"""

import streamlit as st

def render_info_card(title: str, content: str, expanded: bool = False) -> None:
    """
    Renders an expandable information card.
    
    Args:
        title (str): The title of the expander.
        content (str): Markdown formatted text content.
        expanded (bool): Whether the card is open by default.
    """
    with st.expander(title, expanded=expanded):
        st.markdown(content)