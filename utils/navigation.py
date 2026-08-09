"""
navigation.py
-------------
Helper functions for managing internal application navigation and routing.
While Streamlit provides a native sidebar, these functions allow programmatic
page switching using `st.switch_page`.
"""

import streamlit as st

def navigate_to(page_name: str) -> None:
    """
    Programmatically routes the user to a different page.
    
    Args:
        page_name (str): The exact filename of the page (e.g., 'pages/2_Dashboard.py')
    """
    try:
        st.switch_page(page_name)
    except Exception as e:
        st.error(f"Navigation Error: Cannot navigate to {page_name}. Details: {e}")