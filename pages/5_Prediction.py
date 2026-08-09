"""
Pages / 5_Prediction.py

Batch Prediction & Activity Classification Engine.
Allows users to upload sensor feature datasets (561 feature columns),
runs inferences using the trained Random Forest HAR model, displays
interactive predictions, visualizations, and enables CSV export.
"""

import os
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from utils.model_training import load_model, predict
from utils.preprocessing import HARPreprocessor

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Batch Prediction",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --- MODEL LOADING ---
@st.cache_resource
def get_trained_model(model_path: str = "models/random_forest_har.pkl"):
    """Loads the pre-trained HAR model from disk."""
    if not os.path.exists(model_path):
        return None
    try:
        return load_model(model_path)
    except Exception:
        try:
            return joblib.load(model_path)
        except Exception:
            return None


# --- MAIN PAGE HEADER ---
st.title("🔮 Activity Recognition & Batch Prediction")
st.caption(
    "Upload processed sensor telemetry data (561 features) to generate batch"
    " activity predictions."
)
st.divider()

# --- MODEL LOADING & STATUS CHECK ---
model_path = "models/random_forest_har.pkl"
model = get_trained_model(model_path)

if model is None:
    st.error(f"⚠️ Model file not found or corrupted at `{model_path}`.")
    st.info(
        "Please ensure the model file exists in the `models/` directory before"
        " executing predictions."
    )
    st.stop()

# --- STEP 1: FILE UPLOAD ---
st.subheader("📁 1. Upload Sensor Dataset")
uploaded_file = st.file_uploader(
    "Upload a CSV file containing 561 extracted HAR feature channels",
    type=["csv"],
    help=(
        "The CSV must contain exactly 561 numerical feature columns"
        " corresponding to UCI HAR feature vectors."
    ),
)

if uploaded_file is not None:
    try:
        with st.spinner("Reading and parsing uploaded CSV file..."):
            input_df = pd.read_csv(uploaded_file)

            # Restore original HAR feature names if CSV has numeric headers
            try:
                if all(str(col).isdigit() for col in input_df.columns):
                    preprocessor = HARPreprocessor(
                        dataset_path="data/UCI HAR Dataset"
                    )
                    input_df.columns = preprocessor.load_feature_names()
            except Exception:
                pass

        st.success(
            f"Successfully loaded file `{uploaded_file.name}`"
            f" ({input_df.shape[0]} rows, {input_df.shape[1]} columns)."
        )

        # --- STEP 2: DATA PREVIEW & VALIDATION ---
        st.subheader("🔍 2. Data Preview & Feature Validation")

        col_preview, col_info = st.columns([3, 1])
        with col_preview:
            st.write("**Dataset Sample (First 5 Rows):**")
            st.dataframe(input_df.head(), use_container_width=True)

        with col_info:
            st.markdown("#### File Diagnostics")
            st.metric(label="Total Samples", value=f"{input_df.shape[0]:,}")
            st.metric(label="Total Columns", value=f"{input_df.shape[1]}")

        # Validate feature column count (Must be 561)
        numeric_cols = input_df.select_dtypes(include=[np.number]).columns
        is_valid = True

        if input_df.shape[1] != 561:
            if len(numeric_cols) == 561:
                st.warning(
                    f"⚠️ Total columns in CSV is {input_df.shape[1]}, but"
                    " exactly 561 numeric feature columns were detected."
                    " Filtering and using the 561 numeric features for"
                    " prediction."
                )
                X_input = input_df[numeric_cols].copy()
            else:
                is_valid = False
                st.error(
                    "❌ **Validation Failed:** Uploaded dataset has"
                    f" **{input_df.shape[1]}** columns ({len(numeric_cols)}"
                    " numeric), but exactly **561** feature columns are"
                    " required by the HAR model."
                )
                st.info(
                    "💡 **Requirement:** Ensure your CSV contains 561"
                    " preprocessed feature channels extracted from"
                    " accelerometer and gyroscope sensors."
                )
        else:
            X_input = input_df.copy()

        if is_valid:
            st.markdown("---")

            # --- STEP 3: PREDICTION EXECUTION ---
            st.subheader("⚡ 3. Execute Activity Classification")

            predict_btn = st.button(
                "🚀 Run Batch Prediction",
                type="primary",
                use_container_width=True,
            )

            if predict_btn or "predictions_result" in st.session_state:
                if predict_btn:
                    progress_bar = st.progress(0)
                    status_text = st.empty()

                    status_text.text("Initializing prediction engine...")
                    progress_bar.progress(20)

                    try:
                        status_text.text(
                            "Running model inference on feature vectors..."
                        )

                        # Execute inference using utility
                        try:
                            raw_preds = predict(model, X_input)
                        except Exception:
                            raw_preds = model.predict(X_input)

                        progress_bar.progress(70)
                        status_text.text(
                            "Formatting prediction results and distributions..."
                        )

                        # Format prediction array
                        if hasattr(raw_preds, "flatten"):
                            preds_array = raw_preds.flatten()
                        else:
                            preds_array = np.array(raw_preds)

                        # Construct output dataframe
                        results_df = input_df.copy()
                        results_df.insert(
                            0, "Predicted_Activity", preds_array
                        )

                        st.session_state.predictions_result = results_df
                        st.session_state.raw_preds = preds_array

                        progress_bar.progress(100)
                        status_text.empty()
                        progress_bar.empty()
                        st.success(
                            "🎉 Activity classification completed"
                            " successfully!"
                        )
                    except Exception as e:
                        progress_bar.empty()
                        status_text.empty()
                        st.error(f"❌ Error during model prediction: {str(e)}")
                        st.stop()

                results_df = st.session_state.get("predictions_result")
                preds_array = st.session_state.get("raw_preds")

                if results_df is not None:
                    st.markdown("---")

                    # --- STEP 4: PREDICTION RESULTS & DISTRIBUTION CHART ---
                    st.subheader("📊 4. Prediction Results & Analysis")

                    m1, m2, m3 = st.columns(3)
                    total_preds = len(preds_array)
                    unique_acts = pd.Series(preds_array).nunique()
                    top_act = (
                        pd.Series(preds_array).mode()[0]
                        if total_preds > 0
                        else "N/A"
                    )

                    with m1:
                        st.metric(
                            "Total Classified Samples", f"{total_preds:,}"
                        )
                    with m2:
                        st.metric("Unique Activities Detected", f"{unique_acts}")
                    with m3:
                        st.metric("Most Frequent Activity", f"{top_act}")

                    chart_col, table_summary_col = st.columns([1, 1])

                    with chart_col:
                        st.markdown("##### Predicted Activity Distribution")
                        counts = (
                            pd.Series(preds_array)
                            .value_counts()
                            .reset_index()
                        )
                        counts.columns = ["Activity", "Count"]

                        fig = px.bar(
                            counts,
                            x="Activity",
                            y="Count",
                            color="Activity",
                            title="Distribution of Predicted Activities",
                            text_auto=True,
                            template="plotly_white",
                        )
                        fig.update_layout(
                            showlegend=False,
                            margin=dict(l=20, r=20, t=40, b=20),
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(0,0,0,0)",
                        )
                        st.plotly_chart(fig, use_container_width=True)

                    with table_summary_col:
                        st.markdown("##### Activity Breakdown")
                        counts["Percentage"] = (
                            (counts["Count"] / total_preds * 100)
                            .round(2)
                            .astype(str)
                            + "%"
                        )
                        st.dataframe(
                            counts,
                            use_container_width=True,
                            hide_index=True,
                        )

                    # Display Detailed Predictions Table
                    st.markdown("##### Detailed Prediction Table")
                    st.dataframe(
                        results_df,
                        use_container_width=True,
                        hide_index=False,
                    )

                    # --- STEP 5: CSV DOWNLOAD ---
                    st.markdown("---")
                    st.subheader("📥 5. Export Prediction Results")

                    csv_data = results_df.to_csv(index=False).encode("utf-8")

                    st.download_button(
                        label="⬇️ Download Predictions CSV",
                        data=csv_data,
                        file_name=f"har_predictions_{uploaded_file.name}",
                        mime="text/csv",
                        type="primary",
                        use_container_width=True,
                    )

    except Exception as e:
        st.error(f"❌ Error processing uploaded CSV file: {str(e)}")
        st.info("Please verify that the file is a properly formatted CSV.")

else:
    # Default guidance view when no file is uploaded
    st.info(
        "💡 Upload a `.csv` dataset in Step 1 to begin batch activity"
        " classification."
    )

    with st.expander("ℹ️ Expected Dataset Format Guidance"):
        st.markdown(
            """
            - **File Format:** Standard CSV (`.csv`)
            - **Feature Count:** Exactly **561** extracted feature channels per row (time and frequency domain variables from inertial sensor signals).
            - **Target Labels:** Not required in the uploaded file; target activity labels will be assigned by the trained Random Forest model.
            """
        )