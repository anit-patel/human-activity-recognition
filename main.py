"""
main.py
-------
The main entry point for the Streamlit application.
In Streamlit's traditional multipage architecture, running this file starts the app.
It initializes session state, applies the page configuration, and serves as 
a landing redirect or welcome portal.
"""

import streamlit as st

# Import utilities and components
from utils.page_config import setup_page
from utils.session import init_session_state
from utils.theme import load_css
from components.hero import render_hero_section
from components.footer import render_footer
from components.sidebar import render_sidebar_info


def main() -> None:
    """
    Main execution function for the Streamlit application.
    Orchestrates the initial load, session setup, and UI rendering.
    """
    # 1. Apply global page configuration (Must be the first Streamlit command)
    setup_page("Welcome")

    # 2. Load Global CSS
    load_css()

    # 3. Initialize application session state variables
    init_session_state()

    # 3. Render custom sidebar elements (below native navigation)
    render_sidebar_info()

    # 4. Render the main Hero/Welcome section
    render_hero_section()

    # 5. Render application footer
    render_footer()

if __name__ == "__main__":
    main()