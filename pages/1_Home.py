"""
Pages / 1_Home.py

The Home page route. Provides a high-level overview and acts as a dashboard 
entry point. Serves as the explicit link in the sidebar for the HAR Platform.
"""

import streamlit as st
from utils.page_config import setup_page
from components.page_title import render_page_title
from components.hero import render_hero_section
from components.info_card import render_info_card
from components.footer import render_footer

# 1. Setup Page Configuration
setup_page("Home")

# 2. Render Page Title
render_page_title(
    title="Human Activity Recognition Platform", 
    subtitle="AI-powered Human Activity Recognition using Smartphone Sensor Data and Machine Learning."
)

# 3. Render Hero Content
st.write("") # Spacing
render_hero_section()
st.write("") # Spacing

# Action Buttons with Seamless Page Navigation
col_btn1, col_btn2, _ = st.columns([1, 1, 2])
with col_btn1:
    if st.button("📊 Open Dashboard", use_container_width=True, type="primary"):
        st.switch_page("pages/2_Dashboard.py")
with col_btn2:
    if st.button("🤖 Try Prediction", use_container_width=True):
        st.switch_page("pages/5_Prediction.py")

st.markdown("<hr>", unsafe_allow_html=True)

# 4. Clean KPI Metrics Section
st.subheader("Key Performance Metrics")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric("Model Accuracy", "92.6%")
kpi2.metric("Total Samples", "10,299")
kpi3.metric("Features", "561")
kpi4.metric("Activities", "6")

st.write("---")

# 5. Render Informational Cards
st.subheader("Platform Highlights")
col1, col2 = st.columns(2)

with col1:
    render_info_card(
        "Dataset Information", 
        "- **Dataset Source:** UCI HAR Dataset\n"
        "- **Total Samples:** 10,299 Data Points\n"
        "- **Feature Vector:** 561 Extracted Features\n"
        "- **Target Classes:** 6 Activities (Walking, Upstairs, Downstairs, Sitting, Standing, Laying)",
        expanded=True
    )

with col2:
    render_info_card(
        "Machine Learning Model", 
        "- **Algorithm Engine:** Random Forest Classifier\n"
        "- **Performance:** 92.6% Accuracy\n"
        "- **Inference:** Fast Prediction Execution\n"
        "- **Analytics Interface:** Interactive Dashboard with Plotly Visualizations",
        expanded=True
    )

st.write("---")

# 6. Footer
render_footer()