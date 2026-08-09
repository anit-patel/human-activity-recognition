"""
Pages / 5_Profile.py

Human Activity Recognition (HAR) Platform - User Profile & Account Settings.
Provides researcher details, platform activity metrics, technology stack badges,
system preferences, and a detailed activity log.
"""

from datetime import datetime
import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="User Profile | HAR Platform",
    page_icon="👤",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- SESSION STATE INITIALIZATION ---
st.session_state.user_profile = {
    "full_name": "John Doe",
    "username": "johndoe",
    "email": "johndoe@example.com",
    "phone": "+1 (555) 123-4567",
    "department": "Data Analytics",
    "location": "Sample City",
    "role": "Data Analyst",
    "organization": "Demo Organization",
    "last_login": "Today, 09:42 AM",
    "status": "Active",
}

if "settings" not in st.session_state:
    st.session_state.settings = {
        "email_notifications": True,
        "dark_mode": True,
        "auto_save": True,
        "two_factor": False,
    }


# --- HEADER SECTION ---
col_header, col_badge = st.columns([4, 1])

with col_header:
    st.title("👤 User Profile & Account Hub")
    st.caption("Human Activity Recognition Platform • Researcher Dashboard & System Preferences")

with col_badge:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style="text-align: right;">
            <span style="background-color: #0EA5E9; color: white; padding: 6px 14px; border-radius: 20px; font-weight: 600; font-size: 0.85rem;">
                🟢 Active Researcher
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()

# --- USER PROFILE CARD & PLATFORM STATISTICS ---
col_profile_card, col_stats = st.columns([1, 2])

with col_profile_card:
    with st.container(border=True):
        st.markdown(
            """
            <div style="text-align: center; padding: 10px 0;">
                <div style="width: 84px; height: 84px; border-radius: 50%; background-color: #0284C7; color: white; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: bold; margin: 0 auto 12px auto; box-shadow: 0 4px 10px rgba(0,0,0,0.12);">
                    ER
                </div>
                <h3 style="margin: 0; padding: 0;">Dr. Elena Rostova</h3>
                <p style="color: #64748B; margin: 4px 0 12px 0; font-size: 0.95rem; font-weight: 500;">
                    Lead HAR Researcher & ML Engineer
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.divider()
        st.markdown(f"**📧 Email:** `{st.session_state.user_profile['email']}`")
        st.markdown(f"**🏢 Organization:** {st.session_state.user_profile['organization']}")
        st.markdown(f"**🕒 Last Login:** {st.session_state.user_profile['last_login']}")
        st.markdown(f"**🛡️ Account Status:** `{st.session_state.user_profile['status']}`")

with col_stats:
    st.subheader("📊 Platform Statistics")
    stat_col1, stat_col2 = st.columns(2)
    stat_col3, stat_col4 = st.columns(2)

    with stat_col1:
        st.metric(
            label="Experiments Created",
            value="48",
            delta="+5 this month",
        )

    with stat_col2:
        st.metric(
            label="Reports Generated",
            value="124",
            delta="+18 this month",
        )

    with stat_col3:
        st.metric(
            label="Files Uploaded",
            value="312",
            delta="1.4 GB total",
        )

    with stat_col4:
        st.metric(
            label="Last Activity",
            value="15 min ago",
            delta="Sensor Ingestion",
            delta_color="normal",
        )

    st.markdown("---")

    # 5. SKILLS / TECHNOLOGY SECTION
    st.subheader("🛠️ Technology & Skill Stack")
    st.caption("Core technologies and libraries utilized across HAR data pipelines & ML models:")

    skills = [
        ("Python", "#3776AB"),
        ("Streamlit", "#FF4B4B"),
        ("Pandas", "#150458"),
        ("NumPy", "#013243"),
        ("Plotly", "#3F4F75"),
        ("Scikit-learn", "#F7931E"),
    ]

    badge_html = " ".join([
        f'<span style="display: inline-block; background-color: {color}; color: white; padding: 5px 12px; border-radius: 12px; font-size: 0.85rem; font-weight: 600; margin: 4px 2px;">{name}</span>'
        for name, color in skills
    ])
    st.markdown(badge_html, unsafe_allow_html=True)

st.divider()

# --- MAIN CONTENT TABS ---
tab_info, tab_settings, tab_activity = st.tabs([
    "👤 Personal Information",
    "⚙️ Account Settings",
    "📜 Activity Timeline",
])

# 3. PERSONAL INFORMATION SECTION
with tab_info:
    st.subheader("Personal & Professional Details")
    st.caption("Update your profile attributes and organizational details below.")

    with st.form("profile_edit_form"):
        p_col1, p_col2 = st.columns(2)

        with p_col1:
            full_name = st.text_input("Full Name", value=st.session_state.user_profile["full_name"])
            username = st.text_input("Username", value=st.session_state.user_profile["username"])
            email = st.text_input("Email Address", value=st.session_state.user_profile["email"])

        with p_col2:
            phone = st.text_input("Phone Number", value=st.session_state.user_profile["phone"])
            department = st.text_input("Department", value=st.session_state.user_profile["department"])
            location = st.text_input("Location", value=st.session_state.user_profile["location"])

        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("💾 Save Profile Changes", use_container_width=True)

        if submitted:
            st.session_state.user_profile.update({
                "full_name": full_name,
                "username": username,
                "email": email,
                "phone": phone,
                "department": department,
                "location": location,
            })
            st.toast("Profile details updated successfully!", icon="✅")

# 6. ACCOUNT SETTINGS SECTION
with tab_settings:
    st.subheader("Account Preferences & Security Controls")
    st.caption("Configure notifications, environment automation, and access protection.")

    set_col1, set_col2 = st.columns(2)

    with set_col1:
        st.markdown("#### 🔔 System Notifications")
        email_notif = st.toggle(
            "Email Notifications",
            value=st.session_state.settings["email_notifications"],
            help="Receive email alerts when long-running HAR model training completes or reports are ready.",
        )

        st.markdown("#### 🎨 Theme Preferences")
        dark_mode = st.toggle(
            "Dark Mode",
            value=st.session_state.settings["dark_mode"],
            help="Optimizes UI color balance for low-light lab environments.",
        )

    with set_col2:
        st.markdown("#### 💾 Workflow Automation")
        auto_save = st.toggle(
            "Auto Save",
            value=st.session_state.settings["auto_save"],
            help="Automatically preserve feature extraction and filtering settings in memory.",
        )

        st.markdown("#### 🔐 Security & Authentication")
        st.toggle(
            "Two-Factor Authentication",
            value=False,
            disabled=True,
            help="Enhanced security verification via TOTP authenticator app.",
        )
        st.caption("🔒 *Two-Factor Authentication is coming in Phase 2.*")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("💾 Apply Preference Updates", type="primary"):
        st.session_state.settings["email_notifications"] = email_notif
        st.session_state.settings["dark_mode"] = dark_mode
        st.session_state.settings["auto_save"] = auto_save
        st.toast("Account preferences updated successfully!", icon="⚙️")

# 7. ACTIVITY TIMELINE SECTION
with tab_activity:
    st.subheader("Recent User Activity Log")
    st.caption("Audit trail of recent HAR model executions, dataset transformations, and report exports.")

    timeline_events = [
        {
            "time": "Today, 14:28 PM",
            "title": "Model Evaluation Completed",
            "desc": "Executed Random Forest classifier on WISDM Dataset (Walking vs. Running). Accuracy achieved: 96.4%.",
            "tag": "ML Model",
            "color": "#10B981",
        },
        {
            "time": "Today, 11:15 AM",
            "title": "Sensor Data Ingested",
            "desc": "Uploaded 3-axis accelerometer and gyroscope CSV dataset (14,200 time-series samples).",
            "tag": "Data Ingestion",
            "color": "#0284C7",
        },
        {
            "time": "Yesterday, 16:45 PM",
            "title": "Quarterly HAR Analytics Report Exported",
            "desc": "Downloaded executive summary report in PDF and CSV format.",
            "tag": "Export",
            "color": "#8B5CF6",
        },
        {
            "time": "Jul 29, 2026, 09:30 AM",
            "title": "Butterworth Bandpass Filter Applied",
            "desc": "Preprocessed raw Tri-axial inertial signal (Cutoff frequencies: 0.5Hz - 20Hz).",
            "tag": "Preprocessing",
            "color": "#F59E0B",
        },
        {
            "time": "Jul 27, 2026, 15:10 PM",
            "title": "Account Details Updated",
            "desc": "Updated contact phone number and enabled automated email summary reports.",
            "tag": "Security & Profile",
            "color": "#6B7280",
        },
    ]

    for event in timeline_events:
        with st.container(border=True):
            col_t1, col_t2 = st.columns([3, 1])
            with col_t1:
                st.markdown(f"**{event['title']}**")
                st.write(event["desc"])
                st.caption(f"⏱️ {event['time']}")
            with col_t2:
                st.markdown(
                    f"""
                    <div style="text-align: right;">
                        <span style="background-color: {event['color']}; color: white; padding: 4px 10px; border-radius: 8px; font-size: 0.75rem; font-weight: 600;">
                            {event['tag']}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.divider()

# 8. PROFESSIONAL FOOTER
st.markdown(
    """
    <div style="text-align: center; color: #94A3B8; padding: 20px 0 10px 0; font-size: 0.85rem;">
        <p style="margin: 0;"><strong>Human Activity Recognition (HAR) Analytics Platform</strong> • Version 2.4.0 Enterprise</p>
        <p style="margin: 4px 0 0 0;">Designed for Biometrics Research, Kinematic Analytics & Inertial Sensor ML Pipelines.</p>
        <p style="margin: 4px 0 0 0;">© 2026 Human Motion & Biometrics Institute. All rights reserved.</p>
    </div>
    """,
    unsafe_allow_html=True,
)