"""
3_Features.py
-------------
Platform Features & System Capabilities Page.
Provides an overview of data analytics capabilities, ML pipeline workflows,
and the core technology stack driving the platform, extended with an interactive
HAR 561 feature dataset explorer.
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Backend Data and Preprocessing Imports
from utils.data_loader import HARDataLoader
from utils.preprocessing import HARPreprocessor


def load_css() -> None:
    """
    Loads custom CSS styles from assets/css/style.css.
    Ensures unified styling across the Streamlit application.
    """
    css_path = "assets/css/style.css"
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def render_features_header() -> None:
    """Renders the professional page header with title, subtitle, and badge."""
    st.markdown(
        """
        <div class="features-header-wrapper">
            <div class="features-badge">✨ Core Platform Capabilities</div>
            <h1 class="features-title">Enterprise Analytics Toolkit</h1>
            <p class="features-subtitle">
                Explore the powerful features, automated data pipelines, and modern open-source technology 
                stack driving our data platform (Health Intelligence & Machine Learning engines coming in Phase 2).
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_feature_cards() -> None:
    """
    Renders 8 feature cards in a responsive grid layout.
    Each card includes an icon, title, description, and hover animation.
    """
    st.markdown(
        """
        <div class="section-title-wrapper">
            <h2 class="section-heading">🛠️ Key Capabilities</h2>
            <p class="section-subheading">End-to-end tooling designed for real-time sensor processing and analytical workflows.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    features_data = [
        {
            "icon": "📤",
            "title": "Data Upload & Ingestion",
            "desc": "Seamlessly drag & drop CSV, XLSX, or JSON telemetry files with automatic schema parsing and row validation."
        },
        {
            "icon": "🧹",
            "title": "Automated Data Cleaning",
            "desc": "Detect missing records, filter gravitational noise using Butterworth bandpass filters, and handle outliers."
        },
        {
            "icon": "📊",
            "title": "Interactive Data Visualization",
            "desc": "Dynamic signal plots, multi-axis time-series charts, and heatmaps powered by Plotly for deep exploratory analysis."
        },
        {
            "icon": "🤖",
            "title": "Machine Learning Training (Phase 2)",
            "desc": "[Coming in Phase 2] Train Random Forest, SVM, and Deep Neural Networks on extracted signal features with configurable hyperparameters."
        },
        {
            "icon": "🎯",
            "title": "Model Evaluation & Metrics (Phase 2)",
            "desc": "[Coming in Phase 2] Real-time performance scoring including Precision, Recall, F1-Score, ROC-AUC curves, and confusion matrices."
        },
        {
            "icon": "📄",
            "title": "Automated PDF & CSV Reports",
            "desc": "Generate executive analytics summaries, experiment logs, and data processing summaries with a single click."
        },
        {
            "icon": "👥",
            "title": "User & Access Management",
            "desc": "Role-based access control (RBAC) ensuring secure experiment separation and collaborative workspace management."
        },
        {
            "icon": "🛡️",
            "title": "Enterprise Security",
            "desc": "AES-256 encrypted file storage, strict CORS policies, sanitized input validation, and full data privacy compliance."
        }
    ]

    # Render cards using Streamlit layout columns for native responsiveness
    col1, col2 = st.columns(2, gap="medium")

    for idx, feat in enumerate(features_data):
        target_col = col1 if idx % 2 == 0 else col2
        with target_col:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-card-header">
                        <span class="feature-card-icon">{feat['icon']}</span>
                        <h3 class="feature-card-title">{feat['title']}</h3>
                    </div>
                    <p class="feature-card-desc">{feat['desc']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )


def render_workflow_section() -> None:
    """
    Renders an end-to-end data processing pipeline workflow/timeline
    using styled step cards and flow indicators.
    """
    st.markdown(
        """
        <div class="section-title-wrapper" style="margin-top: 2rem;">
            <h2 class="section-heading">🔄 Platform Workflow</h2>
            <p class="section-subheading">A standardized 6-step pipeline from raw telemetry to automated report generation.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    workflow_steps = [
        {"step": "01", "title": "Upload Data", "desc": "Ingest raw CSV / JSON telemetry files", "icon": "📂"},
        {"step": "02", "title": "Clean Data", "desc": "Impute missing values & filter noise", "icon": "⚡"},
        {"step": "03", "title": "Analyze", "desc": "Extract time & frequency domain features", "icon": "📈"},
        {"step": "04", "title": "Train Model (Phase 2)", "desc": "[Coming in Phase 2] Fit Random Forest, SVM & Deep Learning classifiers", "icon": "🧠"},
        {"step": "05", "title": "Predict (Phase 2)", "desc": "[Coming in Phase 2] Execute real-time health activity prediction", "icon": "🔮"},
        {"step": "06", "title": "Generate Report", "desc": "Export PDF summaries & analytics logs", "icon": "📑"},
    ]

    # Render workflow steps in 3-column rows
    w_cols1 = st.columns(3, gap="medium")
    for i in range(3):
        step = workflow_steps[i]
        with w_cols1[i]:
            st.markdown(
                f"""
                <div class="workflow-card">
                    <div class="workflow-step-num">STEP {step['step']}</div>
                    <div class="workflow-card-body">
                        <span class="workflow-icon">{step['icon']}</span>
                        <div>
                            <h4 class="workflow-title">{step['title']}</h4>
                            <p class="workflow-desc">{step['desc']}</p>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("<div class=\"workflow-connector-row\">⬇️</div>", unsafe_allow_html=True)

    w_cols2 = st.columns(3, gap="medium")
    for i in range(3, 6):
        step = workflow_steps[i]
        with w_cols2[i - 3]:
            st.markdown(
                f"""
                <div class="workflow-card">
                    <div class="workflow-step-num">STEP {step['step']}</div>
                    <div class="workflow-card-body">
                        <span class="workflow-icon">{step['icon']}</span>
                        <div>
                            <h4 class="workflow-title">{step['title']}</h4>
                            <p class="workflow-desc">{step['desc']}</p>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )


def render_tech_stack_section() -> None:
    """
    Renders the Technology Stack section displaying key libraries and tools
    inside modern glassmorphism badges/cards.
    """
    st.markdown(
        """
        <div class="section-title-wrapper" style="margin-top: 2rem;">
            <h2 class="section-heading">💻 Built With Modern Tech Stack</h2>
            <p class="section-subheading">Leveraging battle-tested open-source libraries for performance and stability.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    tech_stack = [
        {"name": "Python 3.13+", "category": "Core Language", "icon": "🐍", "color": "#306998"},
        {"name": "Streamlit", "category": "Frontend Framework", "icon": "👑", "color": "#FF4B4B"},
        {"name": "Pandas", "category": "Data Manipulation", "icon": "🐼", "color": "#130754"},
        {"name": "NumPy", "category": "Numerical Computation", "icon": "🔢", "color": "#013243"},
        {"name": "Plotly", "category": "Interactive Charts", "icon": "📊", "color": "#3F4B3B"},
        {"name": "Scikit-learn", "category": "Machine Learning (Phase 2)", "icon": "🔬", "color": "#F7931E"},
        {"name": "Git & GitHub", "category": "Version Control", "icon": "📦", "color": "#F05032"},
    ]

    cols = st.columns(4, gap="small")
    for idx, tech in enumerate(tech_stack):
        target_col = cols[idx % 4]
        with target_col:
            st.markdown(
                f"""
                <div class="tech-badge-card">
                    <span class="tech-badge-icon">{tech['icon']}</span>
                    <div class="tech-badge-info">
                        <span class="tech-badge-name">{tech['name']}</span>
                        <span class="tech-badge-cat">{tech['category']}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )


# ---------------------------------------------------------
# HAR Backend Feature Explorer Integration
# ---------------------------------------------------------
@st.cache_data(show_spinner="Loading 561 HAR features...")
def fetch_har_dataset(dataset_path: str):
    """Loads and preprocesses the UCI HAR dataset using backend utilities."""
    loader = HARDataLoader(dataset_path)
    X_train, X_test, y_train, y_test, labels_df = loader.load_all()
    preprocessor = HARPreprocessor(dataset_path=dataset_path)
    X_train_proc, y_train_proc = preprocessor.preprocess(X_train, y_train)
    return X_train_proc, y_train_proc, labels_df


def render_har_features_explorer() -> None:
    """
    Renders an interactive feature analysis explorer for all 561 HAR feature channels,
    complete with statistics, searchable table, distribution plots, and CSV download.
    """
    st.markdown(
        """
        <div class="section-title-wrapper" style="margin-top: 2rem;">
            <h2 class="section-heading">🧬 HAR 561 Signal Features Explorer</h2>
            <p class="section-subheading">Interactive analysis, statistical metrics, and distribution plots across all 561 extracted sensor features.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    dataset_path = "data/UCI HAR Dataset"
    if not os.path.exists(dataset_path):
        st.warning("⚠️ UCI HAR Dataset directory missing. Feature explorer requires 'data/UCI HAR Dataset'.")
        return

    try:
        X_train_proc, y_train_proc, labels_df = fetch_har_dataset(dataset_path)
    except Exception as e:
        st.error(f"Error loading feature dataset: {e}")
        return

    # Extract target activity series
    activity_col = y_train_proc["Activity"] if isinstance(y_train_proc, pd.DataFrame) else y_train_proc

    # Compute statistics across all 561 features
    stats_df = pd.DataFrame({
        "Feature Index": range(1, len(X_train_proc.columns) + 1),
        "Feature Name": X_train_proc.columns,
        "Mean": X_train_proc.mean().values,
        "Std": X_train_proc.std().values,
        "Min": X_train_proc.min().values,
        "Median": X_train_proc.median().values,
        "Max": X_train_proc.max().values,
    })

    # Search bar & CSV export controls
    col_search, col_dl = st.columns([3, 1])
    with col_search:
        search_query = st.text_input(
            "🔍 Search 561 Feature Names",
            placeholder="e.g. tBodyAcc-mean()-X, fBodyGyro, tGravityAcc..."
        )
    with col_dl:
        st.write("")
        st.write("")
        csv_data = stats_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name="har_561_feature_statistics.csv",
            mime="text/csv",
            use_container_width=True
        )

    # Filter features dataframe based on search term
    if search_query:
        filtered_stats = stats_df[stats_df["Feature Name"].str.contains(search_query, case=False, na=False)]
    else:
        filtered_stats = stats_df

    st.caption(f"Showing {len(filtered_stats)} of {len(stats_df)} feature channels")
    st.dataframe(
        filtered_stats,
        use_container_width=True,
        hide_index=True,
        height=280
    )

    st.write("")
    st.markdown('<div class="dashboard-card-title">📈 Feature Signal Distribution</div>', unsafe_allow_html=True)
    st.caption("Select any feature from the 561 sensor channels to inspect its distribution across physical activities.")

    col_select, col_bins = st.columns([3, 1])
    with col_select:
        selected_feature = st.selectbox(
            "Select Feature Channel to Visualize",
            options=X_train_proc.columns.tolist(),
            index=0
        )
    with col_bins:
        nbins = st.slider("Histogram Bins", min_value=10, max_value=100, value=40, step=5)

    if selected_feature:
        plot_df = pd.DataFrame({
            selected_feature: X_train_proc[selected_feature],
            "Activity": activity_col
        })

        fig = px.histogram(
            plot_df,
            x=selected_feature,
            color="Activity",
            nbins=nbins,
            marginal="box",
            barmode="overlay",
            opacity=0.7,
            title=f"Distribution Profile: {selected_feature}",
            color_discrete_sequence=px.colors.qualitative.Vivid
        )
        fig.update_layout(
            height=420,
            margin=dict(l=20, r=20, t=40, b=20),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, use_container_width=True)


def main() -> None:
    """Main execution function for the Features page."""
    st.set_page_config(
        page_title="Features - Predictive Health Platform",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Load custom styles
    load_css()

    # Render Page Content
    render_features_header()
    st.divider()

    render_feature_cards()
    st.divider()

    render_workflow_section()
    st.divider()

    render_tech_stack_section()
    st.divider()

    # Render HAR 561 Feature Explorer Section
    render_har_features_explorer()

    # Footer note
    st.write("")
    st.caption("🔒 All active core features are monitored continuously for sub-second latency and privacy compliance.")


if __name__ == "__main__":
    main()