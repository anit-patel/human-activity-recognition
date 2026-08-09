"""
test_model.py

Standalone script to test the Machine Learning Pipeline for the HAR Platform.
Uses the existing UCI HAR Dataset and project-specific architecture to load data,
preprocess features, train a Random Forest model, evaluate its performance, 
and serialize the trained artifact.
"""

import os
from utils.data_loader import HARDataLoader
from utils.preprocessing import HARPreprocessor
from utils.model_training import train_model, evaluate_model, save_model


def main():
    print("==================================================")
    print("   HAR Platform - Machine Learning Pipeline Test  ")
    print("==================================================\n")

    dataset_path = "data/UCI HAR Dataset"
    model_save_path = "models/random_forest_har.pkl"

    # Ensure dataset directory exists before proceeding
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(
            f"Dataset not found at '{dataset_path}'. "
            "Please ensure the UCI HAR Dataset is extracted in the correct directory."
        )

    # ---------------------------------------------------------
    # Step 1: Load Data
    # ---------------------------------------------------------
    print(f"[1] Loading UCI HAR Dataset from '{dataset_path}'...")
    data_loader = HARDataLoader(dataset_path)
    
    # Exact unpacking according to existing project architecture
    X_train, X_test, y_train, y_test, labels = data_loader.load_all()
    
    print(f"    [*] Training data shape : X={X_train.shape}, y={y_train.shape}")
    print(f"    [*] Testing data shape  : X={X_test.shape}, y={y_test.shape}")
    print(f"    [*] Labels loaded       : {len(labels)} classes")

    # ---------------------------------------------------------
    # Step 2: Preprocess Data
    # ---------------------------------------------------------
    print("\n[2] Preprocessing Features...")
    print("Before preprocessing")
    preprocessor = HARPreprocessor()
    
    # Preprocessing using exact function signature
    X_train_processed, y_train_processed = preprocessor.preprocess(X_train, y_train)
    print("Train preprocessing done")
    X_test_processed, y_test_processed = preprocessor.preprocess(X_test, y_test)
    print("Test preprocessing done")
    
    print("    [*] Preprocessing complete.")

       # ------------------------------------------------------
    # Step 3: Train Model
    # ---------------------------------------------------------
    print("\n[3] Training Random Forest Classifier...")
    print("Starting model training...")

    model = train_model(
        X_train=X_train_processed,
        y_train=y_train_processed,
        model_name="Random Forest",
        n_estimators=100,
        random_state=42
    )

    print("    [*] Model training complete.")
    # ---------------------------------------------------------
    # Step 4: Evaluate Model
    # ---------------------------------------------------------
    print("\n[4] Evaluating Model Performance...")
    metrics = evaluate_model(model, X_test_processed, y_test_processed)

    print("\n" + "-" * 40)
    print(" 📊 MODEL METRICS SUMMARY")
    print("-" * 40)
    print(f" Accuracy  : {metrics['accuracy']:.4f}")
    print(f" Precision : {metrics['precision']:.4f}")
    print(f" Recall    : {metrics['recall']:.4f}")
    print(f" F1 Score  : {metrics['f1_score']:.4f}")
    print("-" * 40 + "\n")

    # ---------------------------------------------------------
    # Step 5: Save Model
    # ---------------------------------------------------------
    print(f"[5] Saving Model to '{model_save_path}'...")
    save_success = save_model(model, model_save_path)
    
    if save_success:
        print("    [*] Model saved successfully.")
    else:
        print("    [!] Failed to save model.")

    print("\n==================================================")
    print(" ✅ ML Pipeline Test Completed Successfully!")
    print("==================================================")


if __name__ == "__main__":
    main()