"""
theme.py
---------
Loads the global CSS file for the entire Streamlit application.
"""

from pathlib import Path
import streamlit as st


def load_css():
    """
    Load the global CSS stylesheet.
    """

    css_path = Path("assets/css/style.css")

    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as css:
            st.markdown(
                f"<style>{css.read()}</style>",
                unsafe_allow_html=True
            )