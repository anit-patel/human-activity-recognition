"""
Pages / 7_About.py

Human Activity Recognition (HAR) Platform - About Platform & System Overview.
Provides platform architectural vision, core features, technology stack,
workflow pipeline, future product roadmap (Phase 2), and credits.
"""

import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="About | HAR Platform",
    page_icon="ℹ️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --- HELPER FUNCTIONS ---

def render_header():
    """Renders page title, subtitle, and platform version badge."""
    col_header, col_badge = st.columns([4, 1])

    with col_header:
        st.title("ℹ️ About HAR Platform")
        st.caption(
            "Human Activity Recognition Platform • Next-Generation Sensor Intelligence & Motion Analytics"
        )

    with col_badge:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="text-align: right;">
                <span style="background-color: #0284C7; color: white; padding: 6px 14px; border-radius: 20px; font-weight: 600; font-size: 0.85rem;">
                    v2.4.0 Enterprise
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()


def render_about_section():
    """Renders platform introduction, core purpose, and target audience summary."""
    st.subheader("🌐 About the Platform")
    st.markdown(
        """
        The **Human Activity Recognition (HAR) Platform** is an end-to-end data analytics and sensor 
        intelligence suite designed to ingest, process, and analyze multi-axial inertial sensor data 
        (accelerometer and gyroscope time-series). 

        It empowers researchers, data scientists, and biometric engineers to transform complex kinematic 
        signals from wearables, smartphones, and IoT devices into actionable motion insights and physical activity profiles.

        **Built For:**
        - 📚 **Learning & Education:** Serves as a hands-on interactive environment for understanding signal processing, feature engineering, and time-series motion analytics.
        - 🔬 **Academic & Industry Research:** Accelerates biometrics experimentation with standardized benchmarking datasets (UCI HAR, WISDM, PAMAP2) and customizable signal transformation pipelines.
        - 📊 **Data Analytics & Inference:** Delivers real-time visualization, frequency-domain transformations (FFT), and automated report exports for kinematic studies.
        """
    )
    st.markdown("<br>", unsafe_allow_html=True)


def render_mission_vision():
    """Renders Mission and Vision cards side-by-side."""
    st.subheader("🎯 Mission & Vision")
    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 🎯 Our Mission")
            st.write(
                "To democratize advanced kinematic signal processing and machine learning for human motion research "
                "by providing an accessible, modular, and open analytics platform that bridges raw sensor streams with high-precision activity classification."
            )

    with col2:
        with st.container(border=True):
            st.markdown("### 🚀 Our Vision")
            st.write(
                "To become the gold-standard open-source research and prototyping platform for wearable sensor intelligence, "
                "paving the way for next-generation health monitoring, sports science, and context-aware ubiquitous computing."
            )

    st.markdown("<br>", unsafe_allow_html=True)


def render_key_features():
    """Renders feature cards for all key functional modules, clearly highlighting Phase 2 items."""
    st.subheader("✨ Key Platform Features")
    st.caption("Discover the core capabilities available across data ingestion, processing, and visualization.")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("#### 📁 Data Upload")
            st.write(
                "Ingest multi-axis inertial sensor datasets (CSV, Parquet, JSON) with automatic header detection, "
                "sampling frequency calculation, and validation."
            )

        with st.container(border=True):
            st.markdown("#### 📊 Data Visualization")
            st.write(
                "Interactive time-series plots, 3D body orientation vectors, dynamic frequency spectra (FFT), "
                "and tri-axial acceleration overlay charts."
            )

    with col2:
        with st.container(border=True):
            st.markdown("#### 📈 Analytics Dashboard")
            st.write(
                "Compute summary statistics, energy metrics, signal magnitude area (SMA), zero-crossing rates, "
                "and time-domain windowing parameters."
            )

        with st.container(border=True):
            st.markdown("#### 📝 Report Generation")
            st.write(
                "Export complete kinematic analytics reports, signal quality summaries, and feature correlation "
                "matrices into CSV and structured formats."
            )

    with col3:
        with st.container(border=True):
            st.markdown("#### 👤 User Management")
            st.write(
                "Manage researcher profiles, track personal platform activity metrics, customize environment "
                "preferences, and view audit history."
            )

        with st.container(border=True):
            st.markdown("#### 🤖 Machine Learning Module")
            st.markdown(
                """
                <span style="background-color: #FEF3C7; color: #D97706; padding: 2px 8px; border-radius: 6px; font-weight: 600; font-size: 0.75rem;">
                    Phase 2 Coming Soon
                </span>
                """,
                unsafe_allow_html=True,
            )
            st.write(
                "Automated HAR classification pipelines using Random Forest, CNN-LSTM models, hyperparameter tuning, "
                "and real-time activity prediction."
            )

    st.markdown("<br>", unsafe_allow_html=True)


def render_tech_stack():
    """Renders technology stack cards and badges including Phase 2 ML additions."""
    st.subheader("🛠️ Technology Stack")
    st.caption("Built with modern, open-source data science and interactive analytics libraries.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("##### ⚡ Core Engine & Interactive UI")
        tech_core = [
            ("Python 3.11+", "#3776AB", "Core programming environment", "Active"),
            ("Streamlit", "#FF4B4B", "Interactive Web UI & application framework", "Active"),
            ("Pandas", "#150458", "In-memory time-series data manipulation", "Active"),
            ("NumPy", "#013243", "High-performance vector & matrix computations", "Active"),
            ("Plotly", "#3F4F75", "Interactive 2D & 3D kinematic visualization", "Active"),
        ]
        for name, color, desc, status in tech_core:
            st.markdown(
                f"""
                <div style="display: flex; align-items: center; justify-content: space-between; border: 1px solid #E2E8F0; padding: 10px 14px; border-radius: 8px; margin-bottom: 8px;">
                    <div>
                        <span style="background-color: {color}; color: white; padding: 3px 10px; border-radius: 12px; font-weight: 600; font-size: 0.8rem; margin-right: 8px;">{name}</span>
                        <span style="font-size: 0.88rem;">{desc}</span>
                    </div>
                    <span style="color: #10B981; font-weight: bold; font-size: 0.8rem;">{status}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with col2:
        st.markdown("##### 🔮 Machine Learning & Model Ops (Phase 2)")
        tech_p2 = [
            ("Scikit-learn", "#F7931E", "Baseline ML classifiers & cross-validation", "Phase 2"),
            ("Joblib", "#306998", "Model serialization & pipeline caching", "Phase 2"),
            ("PyTorch / TensorFlow", "#EE4C2C", "1D-CNN & ConvLSTM neural networks", "Phase 2"),
            ("ReportLab", "#10B981", "Automated PDF report synthesis & export", "Phase 2"),
        ]
        for name, color, desc, phase in tech_p2:
            st.markdown(
                f"""
                <div style="display: flex; align-items: center; justify-content: space-between; border: 1px solid #E2E8F0; padding: 10px 14px; border-radius: 8px; margin-bottom: 8px;">
                    <div>
                        <span style="background-color: {color}; color: white; padding: 3px 10px; border-radius: 12px; font-weight: 600; font-size: 0.8rem; margin-right: 8px;">{name}</span>
                        <span style="font-size: 0.88rem;">{desc}</span>
                    </div>
                    <span style="background-color: #FEF3C7; color: #D97706; padding: 2px 8px; border-radius: 6px; font-weight: 600; font-size: 0.75rem;">{phase}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)


def render_workflow():
    """Renders 5-step step-by-step platform workflow."""
    st.subheader("🔄 Platform Workflow")
    st.caption("A standardized 5-step pipeline for human activity recognition analytics.")

    cols = st.columns(5)
    steps = [
        ("1️⃣ Upload Data", "Import raw sensor CSV/Parquet files with multi-axis signals."),
        ("2️⃣ Process Data", "Apply noise filters, gravity separation & sliding windowing."),
        ("3️⃣ Analyze", "Extract time & frequency domain statistical feature matrices."),
        ("4️⃣ Visualize", "Explore interactive plots, frequency spectra & activity vectors."),
        ("5️⃣ Generate Reports", "Export formatted summary reports & dataset metrics."),
    ]

    for idx, (title, desc) in enumerate(steps):
        with cols[idx]:
            with st.container(border=True):
                st.markdown(f"**{title}**")
                st.caption(desc)
                if idx < 4:
                    st.markdown(
                        "<div style='text-align: center; color: #0284C7; font-weight: bold; margin-top: 4px;'>➡️</div>",
                        unsafe_allow_html=True,
                    )

    st.markdown("<br>", unsafe_allow_html=True)


def render_roadmap():
    """Renders Future Roadmap (Phase 2) section."""
    st.subheader("🚀 Future Roadmap (Phase 2)")
    st.caption("Upcoming releases and architectural expansions currently under active development.")

    roadmap_items = [
        ("🤖 Machine Learning Models", "Integration of Random Forest, XGBoost, 1D-CNN, and ConvLSTM architectures for end-to-end activity recognition."),
        ("🎯 HAR Activity Prediction", "Real-time activity classification from sensor streams with instant movement detection."),
        ("⚖️ Model Comparison Suite", "Side-by-side evaluation metrics (Accuracy, F1-Score, Confusion Matrix, ROC-AUC) across classifiers."),
        ("📦 Model Deployment & ONNX", "Export trained pipeline weights to ONNX / TensorFlow Lite formats for mobile and edge deployment."),
        ("📄 PDF Report Generation", "One-click generation of publication-ready PDF research summaries with embedded figures."),
        ("🔐 Multi-Tenant Authentication", "Role-based access control (RBAC), OAuth2 login, and encrypted project workspace sharing."),
    ]

    col1, col2 = st.columns(2)
    for idx, (title, desc) in enumerate(roadmap_items):
        target_col = col1 if idx % 2 == 0 else col2
        with target_col:
            with st.container(border=True):
                st.markdown(f"##### {title}")
                st.write(desc)
                st.caption("🏷️ Target Release: Phase 2")

    st.markdown("<br>", unsafe_allow_html=True)


def render_credits():
    """Renders credits and open-source acknowledgments."""
    st.subheader("👏 Credits & Acknowledgments")
    st.caption("Special thanks to the open-source community and research bodies that make this platform possible.")

    st.markdown(
        """
        - **[Streamlit](https://streamlit.io)** — For enabling rapid, powerful web application development in Python.
        - **[Plotly](https://plotly.com)** — For powering responsive, publication-quality 2D and 3D kinematic visualizations.
        - **[Pandas](https://pandas.pydata.org)** & **[NumPy](https://numpy.org)** — For foundational high-performance scientific computing.
        - **[UCI Machine Learning Repository](https://archive.ics.uci.edu)** — For hosting standard HAR benchmarking datasets.
        - **Open Source Community** — For continuous contributions to the Python scientific data ecosystem.
        """
    )


def render_footer():
    """Renders professional footer."""
    st.divider()
    st.markdown(
        """
        <div style="text-align: center; color: #94A3B8; padding: 20px 0 10px 0; font-size: 0.85rem;">
            <p style="margin: 0;"><strong>Human Activity Recognition (HAR) Analytics Platform</strong> • About Module v2.4.0</p>
            <p style="margin: 4px 0 0 0;">Designed for Biometrics Research, Kinematic Analytics & Inertial Sensor ML Pipelines.</p>
            <p style="margin: 4px 0 0 0;">© 2026 Human Motion & Biometrics Institute. All rights reserved.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# --- MAIN EXECUTION ---
render_header()
render_about_section()
render_mission_vision()
render_key_features()
render_tech_stack()
render_workflow()
render_roadmap()
render_credits()
render_footer()