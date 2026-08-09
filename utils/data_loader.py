"""
data_loader.py
----------------
Loads the UCI Human Activity Recognition Dataset.
"""

from pathlib import Path
import pandas as pd


class HARDataLoader:
    """
    Loads the UCI HAR Dataset.
    """

    def __init__(self, dataset_path: str = "data/UCI HAR Dataset"):
        self.dataset_path = Path(dataset_path)

    def load_train(self):
        X_train = pd.read_csv(
    self.dataset_path / "train" / "X_train.txt",
    sep=r"\s+",
    engine="python",
    header=None,
        )

        y_train = pd.read_csv(
            self.dataset_path / "train" / "y_train.txt",
            header=None,
            names=["Activity"],
        )

        return X_train, y_train

    def load_test(self):
        X_test = pd.read_csv(
    self.dataset_path / "test" / "X_test.txt",
    sep=r"\s+",
    engine="python",
    header=None,
)

        y_test = pd.read_csv(
            self.dataset_path / "test" / "y_test.txt",
            header=None,
            names=["Activity"],
        )

        return X_test, y_test

    def load_activity_labels(self):
        labels = pd.read_csv(
    self.dataset_path / "activity_labels.txt",
    sep=r"\s+",
    engine="python",
    header=None,
    names=["ID", "Activity"],
)

        return labels

    def load_all(self):
        X_train, y_train = self.load_train()
        X_test, y_test = self.load_test()
        labels = self.load_activity_labels()

        return X_train, X_test, y_train, y_test, labels