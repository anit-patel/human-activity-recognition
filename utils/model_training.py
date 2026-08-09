"""
utils/model_training.py

Machine Learning utility module for the Human Activity Recognition (HAR) Platform.
Handles model initialization, training, evaluation, saving, and loading.
"""

import os
import joblib
import numpy as np
import pandas as pd
from typing import Dict, Any, List, Optional, Tuple, Union

# Scikit-learn imports for ML pipelines
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_recall_fscore_support

# Map UI-friendly model names to their respective scikit-learn classes
SUPPORTED_MODELS = {
    "Random Forest": RandomForestClassifier,
    "Support Vector Machine (SVM)": SVC,
    "K-Nearest Neighbors (KNN)": KNeighborsClassifier,
    "Logistic Regression": LogisticRegression
}

def get_available_models() -> List[str]:
    """
    Returns a list of supported machine learning models.
    
    Returns:
        List[str]: Names of available models.
    """
    return list(SUPPORTED_MODELS.keys())


def get_model_instance(model_name: str, **kwargs) -> Any:
    """
    Instantiates a scikit-learn model based on the provided name and hyperparameters.
    
    Args:
        model_name (str): The name of the model (must be in SUPPORTED_MODELS).
        **kwargs: Hyperparameters to pass to the model constructor.
        
    Returns:
        Any: An un-fitted scikit-learn estimator instance.
        
    Raises:
        ValueError: If the model_name is not recognized.
    """
    if model_name not in SUPPORTED_MODELS:
        raise ValueError(f"Model '{model_name}' is not supported. Available models: {get_available_models()}")
    
    model_class = SUPPORTED_MODELS[model_name]
    
    # Specific defaults if not provided in kwargs
    if model_name == "Random Forest" and "random_state" not in kwargs:
        kwargs["random_state"] = 42
    elif model_name == "Support Vector Machine (SVM)" and "probability" not in kwargs:
        kwargs["probability"] = True # Enable probability estimates for ROC/AUC later
    elif model_name == "Logistic Regression":
        if "max_iter" not in kwargs: kwargs["max_iter"] = 1000
        if "random_state" not in kwargs: kwargs["random_state"] = 42

    return model_class(**kwargs)


def train_model(
    X_train: Union[pd.DataFrame, np.ndarray], 
    y_train: Union[pd.Series, np.ndarray], 
    model_name: str = "Random Forest", 
    **kwargs
) -> Any:
    """
    Initializes and trains a machine learning model on the provided training data.
    
    Args:
        X_train: Feature matrix.
        y_train: Target labels.
        model_name (str): The name of the model to train.
        **kwargs: Hyperparameters for the model.
        
    Returns:
        Any: A fitted scikit-learn estimator.
    """
    model = get_model_instance(model_name, **kwargs)
    model.fit(X_train, y_train)
    return model


def evaluate_model(
    model: Any, 
    X_test: Union[pd.DataFrame, np.ndarray], 
    y_test: Union[pd.Series, np.ndarray]
) -> Dict[str, Any]:
    """
    Evaluates a trained model on testing data and computes key performance metrics.
    
    Args:
        model: A fitted scikit-learn estimator.
        X_test: Feature matrix for testing.
        y_test: True target labels.
        
    Returns:
        Dict[str, Any]: Dictionary containing accuracy, precision, recall, f1, 
                        classification report, confusion matrix, and class labels.
    """
    y_pred = model.predict(X_test)
    
    # Calculate overall metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='weighted', zero_division=0)
    
    # Generate classification report as a dictionary for easy UI parsing
    class_report_dict = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
    
    # Generate confusion matrix and extract unique labels in sorted order
    labels = sorted(list(set(y_test) | set(y_pred)))
    conf_matrix = confusion_matrix(y_test, y_pred, labels=labels)
    
    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
        "classification_report": class_report_dict,
        "confusion_matrix": conf_matrix,
        "labels": labels
    }


def predict(model: Any, X_new: Union[pd.DataFrame, np.ndarray]) -> np.ndarray:
    """
    Makes predictions using a trained model.
    
    Args:
        model: A fitted scikit-learn estimator.
        X_new: Feature matrix for new data.
        
    Returns:
        np.ndarray: Array of predicted labels.
    """
    return model.predict(X_new)


def predict_proba(model: Any, X_new: Union[pd.DataFrame, np.ndarray]) -> np.ndarray:
    """
    Predicts class probabilities for new data.
    
    Args:
        model: A fitted scikit-learn estimator.
        X_new: Feature matrix for new data.
        
    Returns:
        np.ndarray: Array of predicted probabilities for each class.
        
    Raises:
        AttributeError: If the underlying model does not support predict_proba.
    """
    if hasattr(model, "predict_proba"):
        return model.predict_proba(X_new)
    else:
        raise AttributeError(f"The model '{type(model).__name__}' does not support probability predictions.")


def save_model(model: Any, filepath: str) -> bool:
    """
    Serializes and saves a trained model to disk using joblib.
    
    Args:
        model: A fitted scikit-learn estimator.
        filepath (str): Destination path for the saved model file (e.g., 'models/rf_model.pkl').
        
    Returns:
        bool: True if saving was successful.
        
    Raises:
        IOError: If saving fails.
    """
    try:
        # Ensure the directory exists
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        joblib.dump(model, filepath)
        return True
    except Exception as e:
        raise IOError(f"Failed to save model to {filepath}. Error: {str(e)}")


def load_model(filepath: str) -> Any:
    """
    Loads a serialized model from disk using joblib.
    
    Args:
        filepath (str): Path to the saved model file.
        
    Returns:
        Any: The loaded scikit-learn estimator.
        
    Raises:
        FileNotFoundError: If the file does not exist.
        IOError: If loading fails.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Model file not found at path: {filepath}")
        
    try:
        model = joblib.load(filepath)
        return model
    except Exception as e:
        raise IOError(f"Failed to load model from {filepath}. Error: {str(e)}")