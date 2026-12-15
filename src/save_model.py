
import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

# Read dataset
df = pd.read_csv("data/processed/cleaned_dataset.csv")

X = df.drop("Class", axis=1)
y = df["Class"]

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("fruit", OneHotEncoder(handle_unknown="ignore"), ["Fruit"])
    ],
    remainder="passthrough"
)

# Build model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

# Train on all available cleaned data
model.fit(X, y)

# Create models folder
Path("models").mkdir(exist_ok=True)

# Save model
joblib.dump(model, "models/freshness_model.pkl")

print("Model saved successfully!")
print("Path: models/freshness_model.pkl")
