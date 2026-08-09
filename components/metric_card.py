"""
metric_card.py
--------------
Reusable metric card component for displaying key performance indicators (KPIs).
Supports icons, trend indicators, badges, and modern responsive CSS styling.
"""

import os
import streamlit as st


def load_metric_css() -> None:
    """
    Loads custom CSS styles for metric cards.
    Ensures that dashboard styles are loaded when rendering cards.
    """
    css_path = "assets/css/style.css"
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def render_metric_card(
    label: str,
    value: str,
    delta: str = None,
    delta_type: str = "positive",
    icon: str = "📊",
    subtext: str = "",
) -> None:
    """
    Renders an individual HTML/CSS styled metric card with icon and delta badge.

    Args:
        label (str): Title or metric name.
        value (str): Main metric value string.
        delta (str, optional): Percentage or amount changed.
        delta_type (str): 'positive', 'negative', or 'neutral'.
        icon (str): Emoji or icon representing the metric.
        subtext (str, optional): Additional context string (e.g., 'vs last 30 days').
    """
    # Determine CSS badge class based on trend direction
    delta_html = ""
    if delta:
        if delta_type == "positive":
            badge_class = "metric-delta-pos"
            symbol = "▲"
        elif delta_type == "negative":
            badge_class = "metric-delta-neg"
            symbol = "▼"
        else:
            badge_class = "metric-delta-neutral"
            symbol = "•"

        delta_html = f'<span class="metric-delta {badge_class}">{symbol} {delta}</span>'

    subtext_html = f'<div class="metric-subtext">{subtext}</div>' if subtext else ""

    # Construct clean card HTML
    card_html = f"""
    <div class="metric-card-box">
        <div class="metric-card-header">
            <span class="metric-card-label">{label}</span>
            <span class="metric-card-icon">{icon}</span>
        </div>
        <div class="metric-card-body">
            <div class="metric-card-value">{value}</div>
            {delta_html}
        </div>
        {subtext_html}
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)


def render_metric_row(metrics: list[dict]) -> None:
    """
    Renders a row of metric cards dynamically across Streamlit columns.

    Args:
        metrics (list[dict]): A list of metric dictionaries containing keys like
                              'label', 'value', 'delta', 'delta_type', 'icon', 'subtext'.
    """
    load_metric_css()
    cols = st.columns(len(metrics))

    for i, col in enumerate(cols):
        with col:
            met = metrics[i]
            render_metric_card(
                label=met.get("label", "Metric"),
                value=met.get("value", "N/A"),
                delta=met.get("delta", None),
                delta_type=met.get("delta_type", "positive"),
                icon=met.get("icon", "📈"),
                subtext=met.get("subtext", ""),
            )