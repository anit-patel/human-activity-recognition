"""
hero.py
-------
A modern, responsive Hero section component for the Home page.
Includes advanced typography, CSS integration, and CTA routing.
"""

import os
import streamlit as st
import config
from utils.navigation import navigate_to

def load_hero_css() -> None:
    """
    Loads custom CSS styles for the hero section.
    Checks if the CSS file exists and injects it safely into Streamlit.
    """
    css_path = "assets/css/style.css"
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    else:
        # Fallback empty style if file is missing to prevent errors
        st.markdown("<style></style>", unsafe_allow_html=True)

def render_hero_section() -> None:
    """
    Renders the main welcome hero section.
    Utilizes a responsive two-column layout, custom typography, 
    and primary/secondary Call-To-Action (CTA) buttons.
    """
    # 1. Inject the custom CSS
    load_hero_css()
    
    # 2. Main hero wrapper
    st.markdown('<div class="hero-wrapper">', unsafe_allow_html=True)
    
    # 3. Create responsive columns (Left: Text & CTAs | Right: Hero Image)
    col1, col2 = st.columns([1.2, 1], gap="large")
    
    # --- LEFT COLUMN: Typography and Buttons ---
    with col1:
        # Title, Subtitle, and Description
        st.markdown(
            f'<h1 class="hero-title">Elevate Your Data with {config.APP_NAME}</h1>', 
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="hero-subtitle">Next-Generation Analytics & Machine Learning</div>', 
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="hero-description">'
            'Unlock actionable insights instantly. Our professional Python-based platform '
            'provides scalable data processing, interactive visualizations, and state-of-the-art '
            'predictive models—all in one seamless workspace.'
            '</div>', 
            unsafe_allow_html=True
        )
        
        # CTA Buttons (Using inner columns for side-by-side layout)
        cta_col1, cta_col2 = st.columns(2)
        with cta_col1:
            # Primary Action uses type="primary" for Streamlit's native accent color
            if st.button("📊 View Dashboard", type="primary", use_container_width=True):
                navigate_to("pages/2_Dashboard.py")
        with cta_col2:
            # Secondary Action uses type="secondary"
            if st.button("📈 Explore Features", type="secondary", use_container_width=True):
                navigate_to("pages/3_Features.py")
                
    # --- RIGHT COLUMN: Visuals ---
    with col2:
        # Check if the hero banner image exists
        image_path = "assets/images/hero_banner.png"
        
        if os.path.exists(image_path):
            st.markdown('<div class="hero-image-container">', unsafe_allow_html=True)
            # Display image professionally using Streamlit's native image handler
            st.image(image_path, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            # Modern visual fallback if no image is present
            st.markdown(
                """
                <div class="hero-placeholder">
                    <div style="font-size: 5rem; animation: float 3s ease-in-out infinite;">🚀</div>
                </div>
                """, 
                unsafe_allow_html=True
            )
            
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Bottom spacing
    st.write("")
    st.write("")