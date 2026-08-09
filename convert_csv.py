import pandas as pd

# Read the UCI HAR test data
df = pd.read_csv(
    "data/UCI HAR Dataset/test/X_test.txt",
    sep=r"\s+",
    header=None
)

# Save as CSV
df.to_csv(
    "sample_prediction.csv",
    index=False
)

print("CSV created successfully!")