"""
session.py
----------
Manages Streamlit's execution context variables (st.session_state).
Because Streamlit re-runs scripts top-to-bottom on every interaction,
we use session state to persist data across these re-runs.
"""

import streamlit as st

def init_session_state() -> None:
    """
    Initializes default keys in the session state if they do not exist.
    This prevents KeyError exceptions when accessing state variables.
    """
    default_states = {
        "user_authenticated": False,
        "current_theme": "light",
        "search_query": "",
        "recent_reports": [],
        "notifications": ["Welcome to Phase 1 of the Analytics Platform!"],
        "system_status": "Operational",
        "mock_dataset_loaded": False
    }

    for key, value in default_states.items():
        if key not in st.session_state:
            st.session_state[key] = value

def get_state(key: str, default=None):
    """Safely retrieves a value from session state."""
    return st.session_state.get(key, default)

def set_state(key: str, value) -> None:
    """Safely sets a value in session state."""
    st.session_state[key] = value