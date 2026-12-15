
import pandas as pd
from sklearn.model_selection import train_test_split

# Read cleaned dataset
df = pd.read_csv("data/processed/cleaned_dataset.csv")

# Separate features and target
X = df.drop("Class", axis=1)
y = df["Class"]

# Split data using the same settings
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Find identical feature records
train_records = set(
    pd.MultiIndex.from_frame(X_train).tolist()
)

test_records = set(
    pd.MultiIndex.from_frame(X_test).tolist()
)

overlap = train_records.intersection(test_records)

print("DATA LEAKAGE CHECK")
print("==================")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("Identical feature records in both sets:", len(overlap))

print("\nRepeated feature records in full dataset:")
print(X.duplicated(keep=False).sum())

print("\nUnique feature combinations:", len(train_records.union(test_records)))

print("\nCheck completed!")
