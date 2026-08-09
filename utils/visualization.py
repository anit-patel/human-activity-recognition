"""
utils/visualization.py

Data visualization utilities for the Human Activity Recognition (HAR) Platform.
Provides highly interactive Plotly-based charts for exploratory data analysis,
model evaluation, and performance monitoring.
"""

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import List, Dict, Any, Union


def plot_confusion_matrix(conf_matrix: np.ndarray, labels: List[str]) -> go.Figure:
    """
    Generates an interactive heatmap for a confusion matrix.

    Args:
        conf_matrix (np.ndarray): The confusion matrix 2D array.
        labels (List[str]): List of class labels corresponding to the matrix indices.

    Returns:
        go.Figure: A Plotly Figure object containing the confusion matrix heatmap.
    """
    fig = px.imshow(
        conf_matrix,
        x=labels,
        y=labels,
        labels=dict(x="Predicted Activity", y="True Activity", color="Count"),
        color_continuous_scale="Blues",
        text_auto=True,
        aspect="auto"
    )
    
    fig.update_layout(
        title="Confusion Matrix",
        xaxis_title="Predicted Label",
        yaxis_title="True Label",
        template="plotly_white",
        margin=dict(l=40, r=40, t=60, b=40)
    )
    
    return fig


def plot_feature_importance(importances: np.ndarray, feature_names: List[str], top_n: int = 20) -> go.Figure:
    """
    Plots a horizontal bar chart of the top N most important features.

    Args:
        importances (np.ndarray): Array of feature importance scores.
        feature_names (List[str]): List of feature names matching the importances array.
        top_n (int, optional): Number of top features to display. Defaults to 20.

    Returns:
        go.Figure: A Plotly Figure object of the feature importances.
    """
    if importances is None or len(importances) == 0:
        raise ValueError("Feature importance data is empty. This model may not support feature importances.")

    # Create DataFrame, sort, and select top N
    df = pd.DataFrame({
        'Feature': feature_names,
        'Importance': importances
    })
    df = df.sort_values(by='Importance', ascending=False).head(top_n)
    
    # Sort ascending for Plotly horizontal bar chart (so highest is at the top)
    df = df.sort_values(by='Importance', ascending=True)

    fig = px.bar(
        df,
        x='Importance',
        y='Feature',
        orientation='h',
        title=f"Top {top_n} Feature Importances",
        color='Importance',
        color_continuous_scale="Teal",
    )
    
    fig.update_layout(
        xaxis_title="Importance Score",
        yaxis_title="",
        template="plotly_white",
        margin=dict(l=10, r=40, t=60, b=40)
    )
    
    return fig


def plot_class_distribution(y: Union[pd.Series, np.ndarray, List[Any]], title: str = "Class Distribution") -> go.Figure:
    """
    Plots the distribution (counts) of classes in the provided dataset.

    Args:
        y (Union[pd.Series, np.ndarray, List[Any]]): The target labels.
        title (str, optional): The title of the plot. Defaults to "Class Distribution".

    Returns:
        go.Figure: A Plotly Figure object containing a bar chart of class counts.
    """
    # Calculate counts
    if not isinstance(y, pd.Series):
        y = pd.Series(y)
        
    counts = y.value_counts().reset_index()
    counts.columns = ['Activity', 'Count']
    
    # Sort by count descending
    counts = counts.sort_values(by='Count', ascending=False)

    fig = px.bar(
        counts,
        x='Activity',
        y='Count',
        title=title,
        color='Activity',
        text='Count',
        color_discrete_sequence=px.colors.qualitative.Plotly
    )
    
    fig.update_traces(textposition='outside')
    fig.update_layout(
        xaxis_title="Activity Class",
        yaxis_title="Number of Samples",
        template="plotly_white",
        showlegend=False,
        margin=dict(l=40, r=40, t=60, b=40)
    )
    
    return fig


def plot_metrics(metrics_dict: Dict[str, float]) -> go.Figure:
    """
    Visualizes general classification metrics (e.g., Accuracy, Precision, Recall, F1) as a bar chart.

    Args:
        metrics_dict (Dict[str, float]): Dictionary mapping metric names to their float values (0 to 1).

    Returns:
        go.Figure: A Plotly Figure object displaying the metrics.
    """
    df = pd.DataFrame(list(metrics_dict.items()), columns=['Metric', 'Score'])
    
    # Capitalize metric names for better presentation
    df['Metric'] = df['Metric'].str.replace('_', ' ').str.title()

    fig = px.bar(
        df,
        x='Score',
        y='Metric',
        orientation='h',
        title="Model Performance Metrics",
        text='Score',
        color='Score',
        color_continuous_scale="Viridis"
    )
    
    fig.update_traces(texttemplate='%{text:.4f}', textposition='outside')
    fig.update_layout(
        xaxis_title="Score",
        yaxis_title="",
        template="plotly_white",
        margin=dict(l=40, r=40, t=60, b=40)
    )
    
    return fig


def plot_prediction_distribution(
    y_true: Union[pd.Series, np.ndarray, List[Any]], 
    y_pred: Union[pd.Series, np.ndarray, List[Any]], 
    labels: List[str]
) -> go.Figure:
    """
    Creates a grouped bar chart comparing the distribution of actual vs predicted classes.

    Args:
        y_true (Union[pd.Series, np.ndarray, List[Any]]): Actual target labels.
        y_pred (Union[pd.Series, np.ndarray, List[Any]]): Predicted target labels.
        labels (List[str]): List of all possible class labels to ensure alignment.

    Returns:
        go.Figure: A Plotly Figure object of the grouped bar chart.
    """
    if not isinstance(y_true, pd.Series): y_true = pd.Series(y_true)
    if not isinstance(y_pred, pd.Series): y_pred = pd.Series(y_pred)
    
    true_counts = y_true.value_counts().reindex(labels, fill_value=0)
    pred_counts = y_pred.value_counts().reindex(labels, fill_value=0)
    
    df = pd.DataFrame({
        'Activity': labels,
        'Actual': true_counts.values,
        'Predicted': pred_counts.values
    })
    
    # Melt the dataframe for Plotly Express
    df_melted = df.melt(id_vars='Activity', value_vars=['Actual', 'Predicted'], 
                        var_name='Type', value_name='Count')
                        
    fig = px.bar(
        df_melted, 
        x='Activity', 
        y='Count', 
        color='Type', 
        barmode='group',
        title="Actual vs Predicted Class Distribution",
        color_discrete_map={'Actual': '#1f77b4', 'Predicted': '#ff7f0e'}
    )
    
    fig.update_layout(
        xaxis_title="Activity Class",
        yaxis_title="Number of Samples",
        template="plotly_white",
        legend_title_text="",
        margin=dict(l=40, r=40, t=60, b=40)
    )
    
    return fig


def plot_training_summary(metrics: Dict[str, Any]) -> go.Figure:
    """
    Generates a dashboard-style summary grid of key performance indicators (Gauge/Number charts).

    Args:
        metrics (Dict[str, Any]): Dictionary containing 'accuracy', 'precision', 'recall', and 'f1_score'.

    Returns:
        go.Figure: A Plotly Figure object comprising multiple indicator traces.
    """
    # Extract expected metrics, defaulting to 0 if not found
    acc = metrics.get('accuracy', 0.0)
    prec = metrics.get('precision', 0.0)
    rec = metrics.get('recall', 0.0)
    f1 = metrics.get('f1_score', 0.0)

    fig = make_subplots(
        rows=2, cols=2, 
        specs=[[{'type': 'indicator'}, {'type': 'indicator'}],
               [{'type': 'indicator'}, {'type': 'indicator'}]]
    )

    # Accuracy
    fig.add_trace(go.Indicator(
        mode="number+gauge",
        value=acc * 100,
        number={'suffix': "%", 'valueformat': ".1f"},
        title={'text': "Accuracy"},
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "#10B981"}}
    ), row=1, col=1)

    # Precision
    fig.add_trace(go.Indicator(
        mode="number+gauge",
        value=prec * 100,
        number={'suffix': "%", 'valueformat': ".1f"},
        title={'text': "Precision"},
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "#3B82F6"}}
    ), row=1, col=2)

    # Recall
    fig.add_trace(go.Indicator(
        mode="number+gauge",
        value=rec * 100,
        number={'suffix': "%", 'valueformat': ".1f"},
        title={'text': "Recall"},
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "#F59E0B"}}
    ), row=2, col=1)

    # F1 Score
    fig.add_trace(go.Indicator(
        mode="number+gauge",
        value=f1 * 100,
        number={'suffix': "%", 'valueformat': ".1f"},
        title={'text': "F1 Score"},
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "#8B5CF6"}}
    ), row=2, col=2)

    fig.update_layout(
        title="Training Performance Summary",
        template="plotly_white",
        height=500,
        margin=dict(l=40, r=40, t=80, b=40)
    )

    return fig