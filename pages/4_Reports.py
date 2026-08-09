"""
Pages / 4_Reports.py

Enterprise Reports & Analytics Hub.
Provides comprehensive HAR model evaluation tracking, analytical visualization,
dynamic filtering, data export options, and detailed classification metrics.
"""

import io
import os
from datetime import datetime
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.metrics import (
    accuracy_score,
    precision_recall_fscore_support,
    classification_report,
    confusion_matrix
)

# Project Module Function Imports
from utils.data_loader import HARDataLoader
from utils.preprocessing import HARPreprocessor
from utils.model_training import train_model, evaluate_model, load_model, predict

# PDF Generation Imports
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Reports & Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --- DATA & MODEL LOADING ---
@st.cache_data
def load_har_report_data():
    """
    Loads test dataset, processes signals, loads/evaluates HAR model,
    and returns feature vectors, true targets, predictions, and model metadata.
    """
    dataset_path = "data/UCI HAR Dataset"
    model_path = "models/random_forest_har.pkl"

    loader = HARDataLoader(dataset_path)
    X_train, X_test, y_train, y_test, labels_df = loader.load_all()

    preprocessor = HARPreprocessor(dataset_path=dataset_path)
    X_test_proc, y_test_proc = preprocessor.preprocess(X_test, y_test)

    # Ensure y_test is a clean 1D Series of labels
    if isinstance(y_test_proc, pd.DataFrame) and "Activity" in y_test_proc.columns:
        y_true = y_test_proc["Activity"]
    else:
        y_true = pd.Series(np.ravel(y_test_proc), name="Activity")

    # Load Model using standalone functions
    model = None
    if os.path.exists(model_path):
        try:
            model = load_model(model_path)
        except Exception:
            try:
                model = joblib.load(model_path)
            except Exception:
                model = None

    # Fallback: Train model if not loaded
    if model is None:
        X_train_proc, y_train_proc = preprocessor.preprocess(X_train, y_train)
        model = train_model(X_train_proc, y_train_proc)

    # Get predictions
    try:
        y_pred = predict(model, X_test_proc)
    except Exception:
        y_pred = model.predict(X_test_proc)

    return X_test_proc, y_true, y_pred, model, labels_df


# --- EXPORT HELPERS ---
def convert_df_to_csv(df: pd.DataFrame) -> bytes:
    """Converts a DataFrame into CSV byte stream."""
    return df.to_csv(index=False).encode("utf-8")


def convert_df_to_excel(df: pd.DataFrame) -> bytes:
    """Converts a DataFrame into Excel byte stream using openpyxl or falls back to CSV."""
    output = io.BytesIO()
    try:
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="HAR_Report")
        return output.getvalue()
    except Exception:
        return df.to_csv(index=False).encode("utf-8")


def generate_pdf_report(metrics_summary: dict, class_report_df: pd.DataFrame) -> bytes:
    """Generates an executive PDF report using ReportLab."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    story = []
    styles = getSampleStyleSheet()

    # Title
    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Heading1"],
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#1E3A8A"),
        spaceAfter=12
    )
    story.append(Paragraph("HAR Enterprise Analytics & Model Evaluation Report", title_style))
    story.append(Spacer(1, 10))

    # Executive Summary Paragraph
    normal_style = styles["Normal"]
    story.append(Paragraph(f"<b>Generated On:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", normal_style))
    story.append(Paragraph(f"<b>Model Engine:</b> {metrics_summary['model_name']}", normal_style))
    story.append(Paragraph(f"<b>Evaluation Samples:</b> {metrics_summary['total_samples']:,}", normal_style))
    story.append(Paragraph(f"<b>Feature Channels:</b> {metrics_summary['num_features']} Signals", normal_style))
    story.append(Paragraph(f"<b>Overall Accuracy:</b> {metrics_summary['accuracy']:.2%}", normal_style))
    story.append(Paragraph(f"<b>Weighted F1-Score:</b> {metrics_summary['f1_score']:.2%}", normal_style))
    story.append(Spacer(1, 16))

    # Detailed Table Title
    story.append(Paragraph("<b>Activity Classification Metrics</b>", styles["Heading2"]))
    story.append(Spacer(1, 8))

    # Format Table Data
    headers = ["Activity Class", "Precision", "Recall", "F1-Score", "Support"]
    table_data = [headers]

    for _, row in class_report_df.iterrows():
        table_data.append([
            str(row["Activity Class"]),
            f"{row['Precision']:.4f}" if isinstance(row['Precision'], (int, float)) else str(row['Precision']),
            f"{row['Recall']:.4f}" if isinstance(row['Recall'], (int, float)) else str(row['Recall']),
            f"{row['F1-Score']:.4f}" if isinstance(row['F1-Score'], (int, float)) else str(row['F1-Score']),
            f"{int(row['Support'])}" if isinstance(row['Support'], (int, float)) else str(row['Support'])
        ])

    pdf_table = Table(table_data, hAlign="LEFT")
    pdf_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E40AF")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ]))
    story.append(pdf_table)

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


# Load HAR evaluation resources
try:
    X_test_proc, y_true, y_pred, model, labels_df = load_har_report_data()
    data_loaded = True
except Exception as e:
    data_loaded = False
    load_error = str(e)

# 1. PAGE HEADER
col_header, col_actions = st.columns([3, 1])

with col_header:
    st.title("📊 HAR Reports & Analytics Hub")
    st.caption("Generate, filter, visualize, and export enterprise operational reports for Human Activity Recognition models.")

with col_actions:
    st.write("")
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

st.divider()

if not data_loaded:
    st.error(f"⚠️ Unable to load HAR dataset or trained model: {load_error}")
    st.info("Ensure the dataset is located at 'data/UCI HAR Dataset' and the model file is at 'models/random_forest_har.pkl'.")
    st.stop()

# 2. EXECUTIVE SUMMARY & DATASET / MODEL INFORMATION
st.subheader("📑 Executive Summary & Model Overview")
exec_col1, exec_col2, exec_col3, exec_col4 = st.columns(4)

with exec_col1:
    st.info(f"**Model Engine**\n\n`{type(model).__name__}`")

with exec_col2:
    st.info(f"**Evaluation Samples**\n\n`{len(y_true):,}` Test Vectors")

with exec_col3:
    st.info(f"**Feature Space**\n\n`{X_test_proc.shape[1]}` Extracted Channels")

with exec_col4:
    unique_activities = sorted(y_true.unique().tolist())
    st.info(f"**Target Classes**\n\n`{len(unique_activities)}` Activity Types")

# 3. FILTER SECTION
with st.expander("🔍 Activity & Metric Filters", expanded=True):
    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:
        selected_activities = st.multiselect(
            "Filter Activity Classes",
            options=unique_activities,
            default=unique_activities,
            help="Select one or more activity classes to isolate evaluation scope."
        )

    with filter_col2:
        search_feature = st.text_input(
            "Search Feature Importance",
            placeholder="e.g. tBodyAcc, fBodyGyro, gravity...",
            help="Filter feature importance ranking by feature name keyword."
        )

# Filter dataset based on selected activities
filter_mask = y_true.isin(selected_activities) if selected_activities else pd.Series(True, index=y_true.index)
y_true_filtered = y_true[filter_mask]
y_pred_filtered = pd.Series(y_pred, index=y_true.index)[filter_mask]

st.markdown("---")

# 4. SUMMARY METRIC CARDS
m_col1, m_col2, m_col3, m_col4 = st.columns(4)

if len(y_true_filtered) > 0:
    acc = accuracy_score(y_true_filtered, y_pred_filtered)
    prec, rec, f1, _ = precision_recall_fscore_support(
        y_true_filtered, y_pred_filtered, average="weighted", zero_division=0
    )
else:
    acc, prec, rec, f1 = 0.0, 0.0, 0.0, 0.0

with m_col1:
    st.metric(
        label="Overall Accuracy",
        value=f"{acc:.2%}",
        delta="Filtered Test Batch"
    )

with m_col2:
    st.metric(
        label="Weighted Precision",
        value=f"{prec:.2%}",
        delta="Filtered Precision"
    )

with m_col3:
    st.metric(
        label="Weighted Recall",
        value=f"{rec:.2%}",
        delta="Filtered Recall"
    )

with m_col4:
    st.metric(
        label="Weighted F1 Score",
        value=f"{f1:.2%}",
        delta="Filtered F1 Score"
    )

st.markdown("---")

# HANDLE EMPTY FILTER STATE
if len(y_true_filtered) == 0:
    st.warning("⚠️ No data matches your current activity filter criteria.")
    st.info("Please select at least one activity class in the filter options above.")
else:
    # 5. ANALYTICS CHARTS (PLOTLY)
    st.subheader("📈 Model Analytics & Diagnostics")
    tab_cm, tab_dist, tab_importance = st.tabs([
        "🧩 Confusion Matrix",
        "📊 Prediction vs Ground Truth Distribution",
        "⚡ Feature Importance Ranking"
    ])

    labels_list = sorted(list(set(y_true_filtered.unique()).union(set(y_pred_filtered.unique()))))

    with tab_cm:
        cm = confusion_matrix(y_true_filtered, y_pred_filtered, labels=labels_list)
        
        fig_cm = px.imshow(
            cm,
            x=labels_list,
            y=labels_list,
            color_continuous_scale="Viridis",
            text_auto=True,
            labels=dict(x="Predicted Activity", y="Actual Activity", color="Count"),
            title="Confusion Matrix Heatmap"
        )
        fig_cm.update_layout(
            margin=dict(l=20, r=20, t=50, b=20),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_cm, use_container_width=True)

    with tab_dist:
        actual_counts = y_true_filtered.value_counts().reset_index()
        actual_counts.columns = ["Activity", "Actual Count"]

        pred_counts = pd.Series(y_pred_filtered).value_counts().reset_index()
        pred_counts.columns = ["Activity", "Predicted Count"]

        dist_df = pd.merge(actual_counts, pred_counts, on="Activity", how="outer").fillna(0)

        fig_dist = go.Figure(data=[
            go.Bar(name="Actual Ground Truth", x=dist_df["Activity"], y=dist_df["Actual Count"], marker_color="#2563EB"),
            go.Bar(name="Predicted Activity", x=dist_df["Activity"], y=dist_df["Predicted Count"], marker_color="#10B981")
        ])
        fig_dist.update_layout(
            barmode="group",
            title="Actual Ground Truth vs. Predicted Activity Distribution",
            margin=dict(l=20, r=20, t=50, b=20),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_dist, use_container_width=True)

    with tab_importance:
        if hasattr(model, "feature_importances_"):
            importances = model.feature_importances_
            feature_names = X_test_proc.columns
            fi_df = pd.DataFrame({"Feature": feature_names, "Importance": importances})
            fi_df = fi_df.sort_values(by="Importance", ascending=False)

            if search_feature:
                fi_df = fi_df[fi_df["Feature"].str.contains(search_feature, case=False, na=False)]

            top_fi = fi_df.head(20)

            fig_fi = px.bar(
                top_fi,
                x="Importance",
                y="Feature",
                orientation="h",
                title="Top 20 Extracted Signal Feature Importance",
                color="Importance",
                color_continuous_scale="Blues"
            )
            fig_fi.update_layout(
                yaxis=dict(autorange="reversed"),
                margin=dict(l=20, r=20, t=50, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_fi, use_container_width=True)
        else:
            st.info("The active model does not expose feature_importances_ attribute.")

    st.markdown("---")

    # 6. CLASSIFICATION REPORT TABLE
    st.subheader("📋 Classification Performance Report")

    report_dict = classification_report(
        y_true_filtered, y_pred_filtered, output_dict=True, zero_division=0
    )
    
    report_rows = []
    for key, value in report_dict.items():
        if isinstance(value, dict):
            report_rows.append({
                "Activity Class": key,
                "Precision": round(value["precision"], 4),
                "Recall": round(value["recall"], 4),
                "F1-Score": round(value["f1-score"], 4),
                "Support": int(value["support"])
            })

    class_report_df = pd.DataFrame(report_rows)

    st.dataframe(
        class_report_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Activity Class": st.column_config.TextColumn("Activity Class / Average", width="medium"),
            "Precision": st.column_config.NumberColumn("Precision Score", format="%.4f"),
            "Recall": st.column_config.NumberColumn("Recall Score", format="%.4f"),
            "F1-Score": st.column_config.NumberColumn("F1-Score", format="%.4f"),
            "Support": st.column_config.NumberColumn("Sample Support", format="%d"),
        },
    )

    st.markdown("---")

    # 7. EXPORT SECTION
    st.subheader("📥 Export Analytics & Model Reports")

    exp_col1, exp_col2, exp_col3 = st.columns(3)

    # Detailed export dataframe containing predictions
    pred_export_df = pd.DataFrame({
        "Sample Index": range(1, len(y_true_filtered) + 1),
        "Actual Activity": y_true_filtered.values,
        "Predicted Activity": y_pred_filtered.values,
        "Match Status": y_true_filtered.values == y_pred_filtered.values
    })

    with exp_col1:
        st.markdown("#### 📄 CSV Export")
        st.caption("Download classification report and sample predictions in CSV format.")
        csv_bytes = convert_df_to_csv(pred_export_df)
        st.download_button(
            label="⬇️ Download CSV Data",
            data=csv_bytes,
            file_name=f"har_predictions_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with exp_col2:
        st.markdown("#### 📊 Excel Export")
        st.caption("Download rich spreadsheet containing metrics and evaluation predictions.")
        excel_bytes = convert_df_to_excel(class_report_df)
        st.download_button(
            label="⬇️ Download Excel Metrics",
            data=excel_bytes,
            file_name=f"har_metrics_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

    with exp_col3:
        st.markdown("#### 📑 PDF Executive Summary")
        st.caption("Generate a formatted PDF document containing key model evaluation metrics.")
        
        metrics_summary = {
            "model_name": type(model).__name__,
            "total_samples": len(y_true_filtered),
            "num_features": X_test_proc.shape[1],
            "accuracy": acc,
            "f1_score": f1
        }
        
        pdf_bytes = generate_pdf_report(metrics_summary, class_report_df)
        st.download_button(
            label="⬇️ Download PDF Report",
            data=pdf_bytes,
            file_name=f"har_executive_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )