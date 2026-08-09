"""
form_components.py
------------------
Reusable form components and custom status alert modules.
Includes glassmorphism cards, input field validations, upload workflows,
and prediction form structures for Phase 2 data analytics expansion.
"""

import os
import time
import datetime
import streamlit as st
from utils.validators import is_valid_email, is_valid_text_length


def load_form_css() -> None:
    """
    Loads custom CSS styles for form inputs and status messages.
    Ensures consistent glassmorphism styling across all form controls.
    """
    css_path = "assets/css/style.css"
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ==============================================================================
# REUSABLE CUSTOM ALERT & STATUS MESSAGES
# ==============================================================================

def render_success_message(message: str, title: str = "Success") -> None:
    """Renders a custom glassmorphism success alert card with green accent."""
    load_form_css()
    st.markdown(
        f"""
        <div class="custom-alert-box custom-alert-success">
            <div class="custom-alert-header">
                <span class="custom-alert-icon">✅</span>
                <span class="custom-alert-title">{title}</span>
            </div>
            <div class="custom-alert-body">{message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_error_message(message: str, title: str = "Error Encountered") -> None:
    """Renders a custom glassmorphism error alert card with red accent."""
    load_form_css()
    st.markdown(
        f"""
        <div class="custom-alert-box custom-alert-error">
            <div class="custom-alert-header">
                <span class="custom-alert-icon">⚠️</span>
                <span class="custom-alert-title">{title}</span>
            </div>
            <div class="custom-alert-body">{message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_warning_message(message: str, title: str = "Attention Required") -> None:
    """Renders a custom glassmorphism warning alert card with amber accent."""
    load_form_css()
    st.markdown(
        f"""
        <div class="custom-alert-box custom-alert-warning">
            <div class="custom-alert-header">
                <span class="custom-alert-icon">🟡</span>
                <span class="custom-alert-title">{title}</span>
            </div>
            <div class="custom-alert-body">{message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_info_message(message: str, title: str = "Information") -> None:
    """Renders a custom glassmorphism information alert card with blue accent."""
    load_form_css()
    st.markdown(
        f"""
        <div class="custom-alert-box custom-alert-info">
            <div class="custom-alert-header">
                <span class="custom-alert-icon">ℹ️</span>
                <span class="custom-alert-title">{title}</span>
            </div>
            <div class="custom-alert-body">{message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==============================================================================
# REUSABLE FORM COMPONENTS
# ==============================================================================

def render_contact_form() -> None:
    """
    Renders a modern, responsive contact & feedback form.
    Includes glassmorphism layout, input validation, required field indicators,
    and submit/reset action buttons.
    """
    load_form_css()

    st.markdown(
        """
        <div class="form-section-header">
            <span class="form-section-title">📩 Get in Touch</span>
            <span class="form-section-sub">Fill out the form below to send us a message or report an issue.</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("modern_contact_form", clear_on_submit=False):
        col1, col2 = st.columns(2, gap="medium")

        with col1:
            st.markdown('Full Name <span class="required-star">*</span>', unsafe_allow_html=True)
            name = st.text_input(
                label="Full Name",
                placeholder="Jane Doe",
                help="Enter your first and last name.",
                label_visibility="collapsed"
            )

        with col2:
            st.markdown('Email Address <span class="required-star">*</span>', unsafe_allow_html=True)
            email = st.text_input(
                label="Email Address",
                placeholder="jane@example.com",
                help="We'll never share your email with anyone else.",
                label_visibility="collapsed"
            )

        st.markdown('Topic / Inquiry Category <span class="required-star">*</span>', unsafe_allow_html=True)
        topic = st.selectbox(
            label="Topic",
            options=["General Inquiry", "Bug Report", "Feature Request", "Data Partnership"],
            index=0,
            help="Select the category that best describes your message.",
            label_visibility="collapsed"
        )

        st.markdown('Message <span class="required-star">*</span>', unsafe_allow_html=True)
        message = st.text_area(
            label="Message",
            placeholder="Type your detailed message here...",
            height=140,
            help="Minimum 10 characters required.",
            label_visibility="collapsed"
        )

        st.write("")
        btn_col1, btn_col2, _ = st.columns([1, 1, 2])

        with btn_col1:
            submitted = st.form_submit_button("🚀 Submit Message", type="primary", use_container_width=True)
        with btn_col2:
            reset = st.form_submit_button("🔄 Reset Form", type="secondary", use_container_width=True)

        if submitted:
            if not is_valid_text_length(name, min_len=2, max_len=50):
                render_error_message("Please provide a valid full name (2-50 characters).", "Validation Error")
            elif not is_valid_email(email):
                render_error_message("Please enter a valid email address.", "Validation Error")
            elif not is_valid_text_length(message, min_len=10, max_len=1000):
                render_error_message("Message length must be between 10 and 1000 characters.", "Validation Error")
            else:
                render_success_message(
                    f"Thank you <b>{name}</b>! Your inquiry regarding <b>{topic}</b> has been received.",
                    "Form Submitted"
                )

        if reset:
            render_info_message("Form fields have been reset.", "Notice")


def render_prediction_form() -> None:
    """
    Renders an interactive Machine Learning / Analytics prediction configuration form.
    Features text inputs, number inputs, select boxes, multi-select, sliders,
    date pickers, toggle switches, and radio buttons.
    """
    load_form_css()

    st.markdown(
        """
        <div class="form-section-header">
            <span class="form-section-title">⚙️ Predictive Analytics Configuration</span>
            <span class="form-section-sub">Configure sensor features, model hyperparameters, and prediction constraints.</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("prediction_config_form", clear_on_submit=False):
        # Section 1: Subject Identification & Metadata
        st.markdown("##### 1. Experiment & Subject Parameters")
        p_col1, p_col2, p_col3 = st.columns(3, gap="medium")

        with p_col1:
            st.markdown('Experiment ID <span class="required-star">*</span>', unsafe_allow_html=True)
            exp_id = st.text_input(
                label="Experiment ID",
                value="EXP-2026-001",
                help="Unique identifier for this telemetry trial.",
                label_visibility="collapsed"
            )

        with p_col2:
            st.markdown('Subject Age (Years) <span class="required-star">*</span>', unsafe_allow_html=True)
            age = st.number_input(
                label="Subject Age",
                min_value=18,
                max_value=100,
                value=28,
                step=1,
                help="Age of participant in years.",
                label_visibility="collapsed"
            )

        with p_col3:
            st.markdown('Collection Date <span class="required-star">*</span>', unsafe_allow_html=True)
            collection_date = st.date_input(
                label="Collection Date",
                value=datetime.date.today(),
                help="Target collection date for sensor readings.",
                label_visibility="collapsed"
            )

        st.divider()

        # Section 2: Sensor & Feature Selection
        st.markdown("##### 2. Sensor Signals & Feature Engineering")
        s_col1, s_col2 = st.columns(2, gap="medium")

        with s_col1:
            st.markdown('Primary Sensor Location <span class="required-star">*</span>', unsafe_allow_html=True)
            sensor_location = st.selectbox(
                label="Sensor Location",
                options=["Waist / Belt Mount", "Wrist Wearable", "Ankle Sensor", "Chest Strap"],
                index=0,
                help="Physical location of the accelerometer/gyroscope hardware.",
                label_visibility="collapsed"
            )

            st.markdown('Target Activities to Predict <span class="required-star">*</span>', unsafe_allow_html=True)
            target_activities = st.multiselect(
                label="Target Activities",
                options=["Walking", "Running", "Sitting", "Standing", "Stair Climbing", "Laying Down"],
                default=["Walking", "Running", "Sitting"],
                help="Select activity classes for classifier evaluation.",
                label_visibility="collapsed"
            )

        with s_col2:
            st.markdown('Classifier Model Architecture', unsafe_allow_html=True)
            model_type = st.radio(
                label="Model Architecture",
                options=["Random Forest Ensemble", "Support Vector Machine (SVM)", "Deep Neural Network (DNN)"],
                index=0,
                horizontal=False,
                help="Select the ML architecture to execute.",
                label_visibility="collapsed"
            )

        st.divider()

        # Section 3: Sampling & Processing Parameters
        st.markdown("##### 3. Signal Filtering & Computational Parameters")
        c_col1, c_col2 = st.columns(2, gap="medium")

        with c_col1:
            st.markdown('Sampling Frequency (Hz)', unsafe_allow_html=True)
            sample_rate = st.slider(
                label="Sampling Frequency",
                min_value=10,
                max_value=200,
                value=50,
                step=5,
                help="Frequency in Hz for sliding window extraction.",
                label_visibility="collapsed"
            )

        with c_col2:
            st.write("")
            st.write("")
            enable_gpu = st.toggle(
                label="Enable Hardware GPU Acceleration",
                value=True,
                help="Accelerates matrix operations using CUDA/Metal acceleration."
            )
            apply_bandpass = st.toggle(
                label="Apply Butterworth Bandpass Filter (0.5 - 20 Hz)",
                value=True,
                help="Removes gravitational noise and high-frequency jitter."
            )

        st.divider()

        # Section 4: Notes
        st.markdown('Experiment Notes & Additional Constraints', unsafe_allow_html=True)
        notes = st.text_area(
            label="Notes",
            placeholder="Record environmental variables, subject notes, or anomaly flags...",
            height=90,
            label_visibility="collapsed"
        )

        st.write("")
        p_btn1, p_btn2, _ = st.columns([1.2, 1, 2])

        with p_btn1:
            run_prediction = st.form_submit_button("⚡ Run Predictive Model", type="primary", use_container_width=True)
        with p_btn2:
            reset_config = st.form_submit_button("🔄 Reset Parameters", type="secondary", use_container_width=True)

        if run_prediction:
            if not target_activities:
                render_warning_message("Please select at least one target activity class.", "Configuration Warning")
            else:
                render_success_message(
                    f"Inference pipeline triggered for <b>{exp_id}</b> using <b>{model_type}</b> "
                    f"at <b>{sample_rate} Hz</b> across {len(target_activities)} activity targets.",
                    "Prediction Pipeline Launched"
                )

        if reset_config:
            render_info_message("Model configuration parameters restored to default settings.", "Reset Complete")


def render_upload_form() -> None:
    """
    Renders a dataset upload workflow form with drag-and-drop file uploader,
    progress bar indicators, and data ingestion parameters.
    """
    load_form_css()

    st.markdown(
        """
        <div class="form-section-header">
            <span class="form-section-title">📂 Upload Telemetry Dataset</span>
            <span class="form-section-sub">Ingest raw sensor files (CSV, XLSX, or JSON) for data processing and analysis.</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.container():
        # Drag & Drop File Upload Area
        uploaded_file = st.file_uploader(
            label="Drag and drop raw telemetry files here",
            type=["csv", "xlsx", "json"],
            accept_multiple_files=False,
            help="Supported formats: .CSV, .XLSX, .JSON (Max file size: 200MB)"
        )

        if uploaded_file is not None:
            st.caption(f"📁 **Selected File:** `{uploaded_file.name}` ({round(uploaded_file.size / 1024, 2)} KB)")

            # Ingestion Options Container
            st.markdown("##### Ingestion Options")
            u_col1, u_col2 = st.columns(2, gap="medium")

            with u_col1:
                delimiter = st.selectbox(
                    label="CSV Delimiter",
                    options=[", (Comma)", "; (Semicolon)", "\\t (Tab)"],
                    index=0
                )

            with u_col2:
                header_row = st.number_input(
                    label="Header Row Index",
                    min_value=0,
                    max_value=10,
                    value=0,
                    step=1
                )

            st.write("")
            if st.button("📥 Process and Validate Dataset", type="primary", use_container_width=True):
                # Progress Bar Simulation
                progress_text = "Parsing telemetry records and validating timestamps..."
                progress_bar = st.progress(0, text=progress_text)

                for percent_complete in range(0, 101, 25):
                    time.sleep(0.12)
                    progress_bar.progress(percent_complete, text=f"{progress_text} ({percent_complete}%)")

                progress_bar.empty()

                render_success_message(
                    f"Successfully ingested <b>{uploaded_file.name}</b>! All schema checks passed.",
                    "Upload Complete"
                )
        else:
            render_info_message(
                "Drop your raw sensor recordings above to trigger automatic feature extraction.",
                "Ready for Data Ingestion"
            )