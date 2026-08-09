"""
Pages / 6_Contact.py

Human Activity Recognition (HAR) Platform - Contact & Technical Support.
Provides researcher support channels, inquiry submission form, quick-help options,
frequently asked questions (FAQ), and platform community references.
"""

import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Contact & Support | HAR Platform",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --- HELPER FUNCTIONS ---
def render_header():
    """Renders page title, subtitle, and operational status badge."""
    col_header, col_badge = st.columns([4, 1])

    with col_header:
        st.title("💬 Contact & Support Hub")
        st.caption(
            "Human Activity Recognition Platform • Engineering Support, Documentation & Research Collaboration"
        )

    with col_badge:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="text-align: right;">
                <span style="background-color: #10B981; color: white; padding: 6px 14px; border-radius: 20px; font-weight: 600; font-size: 0.85rem;">
                    🟢 Support System Online
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()


def render_contact_info():
    """Renders primary direct contact channels and location details."""
    st.subheader("📍 Direct Contact Channels")
    info_col1, info_col2, info_col3, info_col4 = st.columns(4)

    with info_col1:
        with st.container(border=True):
            st.markdown("##### 📧 Email Us")
            st.markdown("`support@har-analytics.org`")
            st.caption("Response time: < 4 hours")

    with info_col2:
        with st.container(border=True):
            st.markdown("##### 📞 Phone Support")
            st.markdown("**+1 (800) 555-0199**")
            st.caption("Toll-free research hotline")

    with info_col3:
        with st.container(border=True):
            st.markdown("##### 🕒 Office Hours")
            st.markdown("**Mon - Fri: 8:00 - 18:00 EST**")
            st.caption("Weekend support on-call")

    with info_col4:
        with st.container(border=True):
            st.markdown("##### 🏛️ Main Laboratory")
            st.markdown("**Boston, MA 02215, USA**")
            st.caption("Kinematic & Sensor Intelligence Lab")

    st.markdown("<br>", unsafe_allow_html=True)


def render_contact_form():
    """Renders the user inquiry submission form and displays success state upon submission."""
    st.subheader("✉️ Send us a Message")
    st.caption("Submit your inquiry directly to our engineering and research support team.")

    if "form_submitted" not in st.session_state:
        st.session_state.form_submitted = False

    with st.form("contact_support_form", clear_on_submit=True):
        f_col1, f_col2 = st.columns(2)

        with f_col1:
            full_name = st.text_input(
                "Full Name *",
                placeholder="Dr. Alex Mercer",
            )
            subject = st.selectbox(
                "Inquiry Subject *",
                options=[
                    "Technical Support",
                    "Dataset Ingestion / Sensor Models",
                    "Bug Report",
                    "Feature Request",
                    "Research Collaboration",
                    "General Inquiry",
                ],
            )

        with f_col2:
            email = st.text_input(
                "Email Address *",
                placeholder="alex.mercer@lab.org",
            )
            urgency = st.select_slider(
                "Urgency Level",
                options=["Low", "Normal", "High", "Critical"],
                value="Normal",
            )

        message = st.text_area(
            "Message / Problem Description *",
            placeholder="Describe your question, model issue, dataset parameters, or feature request in detail...",
            height=140,
        )

        submit_btn = st.form_submit_button(
            "🚀 Submit Message",
            use_container_width=True,
            type="primary",
        )

        if submit_btn:
            if not full_name.strip() or not email.strip() or not message.strip():
                st.error("⚠️ Please fill in all required fields (Name, Email, and Message).")
            elif "@" not in email or "." not in email:
                st.error("⚠️ Please enter a valid email address.")
            else:
                st.session_state.form_submitted = True
                st.session_state.submitted_details = {
                    "name": full_name,
                    "email": email,
                    "subject": subject,
                    "urgency": urgency,
                }

    if st.session_state.form_submitted:
        details = st.session_state.get("submitted_details", {})
        st.success(
            f"✅ **Message Sent Successfully!** Thank you, **{details.get('name', 'Researcher')}**. "
            f"Our team has received your ticket regarding **'{details.get('subject', 'Inquiry')}'** "
            f"(Urgency: `{details.get('urgency', 'Normal')}`) and a response will be sent to `{details.get('email', '')}` shortly."
        )
        st.toast("Ticket submitted successfully!", icon="🎟️")


def render_quick_support():
    """Renders rapid resolution support cards."""
    st.subheader("⚡ Quick Support Options")
    st.caption("Select a category below for rapid resolution or documentation guidance.")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("#### 🛠️ Technical Support")
            st.write(
                "Direct assistance with sensor filtering algorithms, signal processing pipelines, "
                "or model inference latency."
            )
            st.link_button("Access Tech Support", "https://github.com", use_container_width=True)

        with st.container(border=True):
            st.markdown("#### 🐛 Bug Report")
            st.write(
                "Encountered a dataset parsing error or unexpected UI behavior? "
                "Submit a reproducible bug report."
            )
            st.link_button("Report a Bug", "https://github.com", use_container_width=True)

    with col2:
        with st.container(border=True):
            st.markdown("#### 📚 Knowledge Base & Docs")
            st.write(
                "Explore complete technical documentation, dataset schemas (UCI HAR, WISDM), "
                "and API reference manuals."
            )
            st.link_button("View Documentation", "https://github.com", use_container_width=True)

        with st.container(border=True):
            st.markdown("#### 💡 Feature Request")
            st.write(
                "Propose new deep learning activity classification models, pre-processing filters, "
                "or export formats."
            )
            st.link_button("Propose Feature", "https://github.com", use_container_width=True)


def render_faqs():
    """Renders expandable frequently asked questions section."""
    st.subheader("❓ Frequently Asked Questions (FAQ)")
    st.caption("Quick answers to common questions about the Human Activity Recognition Platform.")

    faqs = [
        (
            "How do I import custom accelerometer and gyroscope time-series data?",
            "You can upload CSV or Parquet files containing tri-axial accelerometer (X, Y, Z) and gyroscope values via the Dataset Management section. The platform automatically identifies timestamp columns, sampling rate (Hz), and sensor axes provided standard header naming conventions are followed.",
        ),
        (
            "What pre-trained activity recognition models are supported out of the box?",
            "The platform ships with pre-trained models including Random Forest, Support Vector Machines (SVM), 1D Convolutional Neural Networks (CNN), and LSTM networks trained on standard reference benchmarks (UCI HAR Dataset, WISDM, and PAMAP2).",
        ),
        (
            "Which signal filtering techniques can I apply to raw inertial sensor data?",
            "You can configure Butterworth Bandpass Filters (0.5Hz - 20Hz), Median Filters for impulse spike removal, and Moving Average Smoothing. Both gravity component isolation and linear acceleration separation are fully supported.",
        ),
        (
            "How does sliding window segmentation work in feature extraction?",
            "Sensor data is segmented using fixed-size sliding time windows (typically 2.56 seconds with 50% overlap). Features across time-domain (mean, std, zero-crossing) and frequency-domain (FFT energy, spectral entropy) are computed per window.",
        ),
        (
            "What export formats are supported for processed features and trained model weights?",
            "You can export feature matrices to CSV, Excel, or Parquet format. Trained machine learning model weights can be downloaded as ONNX models or serialized Python pickle/joblib files for edge deployment.",
        ),
        (
            "How can I report an issue or contribute to the platform codebase?",
            "You can submit bug reports or feature requests via the Contact Form on this page or directly open an Issue / Pull Request on our official GitHub repository.",
        ),
    ]

    for question, answer in faqs:
        with st.expander(f"🔹 {question}"):
            st.write(answer)


def render_community():
    """Renders social and community links."""
    st.subheader("🌐 Community & Developer Resources")
    st.caption("Connect with the open-source HAR community and platform maintainers.")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.link_button("💻 GitHub Repository", "https://github.com", use_container_width=True)

    with col2:
        st.link_button("👔 LinkedIn Network", "https://linkedin.com", use_container_width=True)

    with col3:
        st.link_button("📖 Online Documentation", "https://docs.streamlit.io", use_container_width=True)

    with col4:
        st.link_button("✉️ Direct Email Support", "mailto:support@har-analytics.org", use_container_width=True)


def render_footer():
    """Renders professional footer."""
    st.divider()
    st.markdown(
        """
        <div style="text-align: center; color: #94A3B8; padding: 20px 0 10px 0; font-size: 0.85rem;">
            <p style="margin: 0;"><strong>Human Activity Recognition (HAR) Analytics Platform</strong> • Support Hub v2.4.0</p>
            <p style="margin: 4px 0 0 0;">Engineered for Biometrics Research, Motion Intelligence & Machine Learning Workflows.</p>
            <p style="margin: 4px 0 0 0;">© 2026 Human Motion & Biometrics Institute. All rights reserved.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# --- MAIN EXECUTION FLOW ---
render_header()
render_contact_info()

main_col1, main_col2 = st.columns([7, 5])

with main_col1:
    render_contact_form()

with main_col2:
    render_quick_support()

st.markdown("---")
render_faqs()

st.markdown("---")
render_community()

render_footer()