"""
preprocessing.py
----------------
Preprocesses the Human Activity Recognition Dataset.
"""

from pathlib import Path
import pandas as pd


class HARPreprocessor:
    """
    Handles preprocessing for the HAR Dataset.
    """

    def __init__(self, dataset_path="data/UCI HAR Dataset"):
        self.dataset_path = Path(dataset_path)

    def load_feature_names(self):
        """
        Load all 561 feature names.
        """
        features = pd.read_csv(
            self.dataset_path / "features.txt",
            sep=r"\s+",
            engine="python",
            header=None,
            names=["Index", "Feature"],
        )

        feature_names = features["Feature"].tolist()

        # Make duplicate names unique
        unique_names = []
        counts = {}

        for name in feature_names:
            if name in counts:
                counts[name] += 1
                unique_names.append(f"{name}_{counts[name]}")
            else:
                counts[name] = 0
                unique_names.append(name)

        return unique_names

    def load_activity_map(self):
        """
        Load activity labels.
        """
        labels = pd.read_csv(
            self.dataset_path / "activity_labels.txt",
            sep=r"\s+",
            engine="python",
            header=None,
            names=["ID", "Activity"],
        )

        return dict(zip(labels.ID, labels.Activity))

    def preprocess(self, X, y):
        """
        Apply preprocessing.
        """

        # Add proper column names
        X.columns = self.load_feature_names()

        # Convert activity numbers to names
        activity_map = self.load_activity_map()

        y["Activity"] = y["Activity"].map(activity_map)

        return X, y