"""
sidebar.py
----------
Custom components injected into the Streamlit native sidebar.
Enhances the default navigation with branding, system status, 
and project information using modern custom CSS.
"""

import os
import streamlit as st
import config
from utils.session import get_state

def load_sidebar_css() -> None:
    """
    Loads custom CSS styles. 
    Ensures that custom styling is applied whenever the sidebar is rendered.
    """
    css_path = "assets/css/style.css"
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def render_sidebar_info() -> None:
    """
    Appends metadata, branding, and a modern system status card 
    to the native Streamlit sidebar.
    """
    # 1. Inject the custom CSS
    load_sidebar_css()
    
    with st.sidebar:
        st.divider()
        
        # 2. Branding / Logo Section
        logo_path = "assets/images/logo.png"
        if os.path.exists(logo_path):
            # Display image professionally and responsively
            st.image(logo_path, use_container_width=True)
            
        # Title and Version Info
        st.markdown(
            f'<div class="sidebar-title">{config.APP_NAME}</div>'
            f'<div class="sidebar-version">Version {config.APP_VERSION}</div>',
            unsafe_allow_html=True
        )
        
        st.write("") # Vertical Spacing
        
        # 3. Modern System Status Card
        # Fetch status from session state safely
        status = get_state("system_status") or "Operational"
        
        # Dynamic color and text based on system status
        if status.lower() == "operational":
            dot_color = "#10B981"  # Emerald Green
            status_text = "System Operational"
        else:
            dot_color = "#F59E0B"  # Amber/Yellow
            status_text = f"Status: {status}"
            
        st.markdown(
            f"""
            <div class="status-card">
                <div style="display: flex; align-items: center; gap: 10px;">
                    <span class="status-indicator" style="background-color: {dot_color}; box-shadow: 0 0 6px {dot_color}80;"></span>
                    <span style="font-weight: 600; font-size: 0.85rem;">{status_text}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.write("") # Vertical Spacing
        
        # 4. Clean Project Information Section
        st.markdown('<div class="sidebar-section-title">Project Info</div>', unsafe_allow_html=True)
        
        st.markdown(
            f"""
            <div class="project-info">
                <b>Developer:</b><br>{config.DEVELOPER_NAME}<br><br>
                <b>Architecture:</b><br>Phase 1 (Template)
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.divider()