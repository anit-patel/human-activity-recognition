"""
status_messages.py
------------------
Wrappers for standard Streamlit alerts to maintain consistency.
"""

import streamlit as st

def show_construction_warning() -> None:
    """Displays a standardized warning that the module is in Phase 1."""
    st.warning("🚧 **Under Construction**: This module is part of the Phase 2 implementation plan.")