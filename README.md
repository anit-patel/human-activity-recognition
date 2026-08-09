# Human Activity Recognition (HAR) Platform

An AI-powered web application that recognizes human activities from smartphone sensor data using Machine Learning.

## 📌 Project Overview

The **Human Activity Recognition (HAR) Platform** is a Python-based web application developed using Streamlit. It analyzes processed smartphone sensor data and uses a trained Machine Learning model to classify different human activities.

The platform provides a simple interface for uploading sensor datasets, validating the data, running batch predictions, visualizing results, and downloading prediction results.

## 🎯 Proposed Solution

The Human Activity Recognition (HAR) Platform provides:

- Upload Sensor Dataset (CSV)
- Automatic Data Validation
- Feature Preparation and Preprocessing
- Human Activity Prediction using Random Forest
- Interactive Dashboard and Data Visualization
- Batch Prediction for Multiple Samples
- Detailed Prediction Results
- Downloadable CSV Results
- Simple and User-Friendly Interface

## 🚀 Main Features

### 1. Dataset Upload
Users can upload a CSV file containing the required HAR sensor features.

### 2. Data Validation
The application checks the uploaded dataset and verifies that the required feature structure is available.

### 3. Machine Learning Prediction
The trained Random Forest Classifier analyzes the feature values and predicts the corresponding human activity.

### 4. Batch Prediction
Multiple sensor-data samples can be processed at the same time.

### 5. Interactive Visualization
Prediction results are displayed using charts, tables, counts, and percentages.

### 6. Prediction Analysis
The application shows:

- Total Classified Samples
- Unique Activities Detected
- Most Frequent Activity
- Activity Distribution
- Activity Count
- Activity Percentage
- Detailed Prediction Table

### 7. Result Export
Users can download the prediction results as a CSV file for further analysis or record keeping.

## 🧠 Machine Learning Model

The project uses a **Random Forest Classifier** for Human Activity Recognition.

The trained model is stored in:

```text
models/random_forest_har.pkl