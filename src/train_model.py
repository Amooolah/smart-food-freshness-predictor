
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Read cleaned dataset
df = pd.read_csv("data/processed/cleaned_dataset.csv")

# 2. Define features and target
X = df.drop("Class", axis=1)
y = df["Class"]

# 3. Define categorical and numerical columns
categorical_features = ["Fruit"]

numerical_features = [
    "Temp",
    "Humid (%)",
    "Light (Fux)",
    "CO2 (pmm)"
]

# 4. Encode fruit type
preprocessor = ColumnTransformer(
    transformers=[
        (
            "fruit",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)

# 5. Build model pipeline
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

# 6. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 7. Train model
model.fit(X_train, y_train)

# 8. Make predictions
y_pred = model.predict(X_test)

# 9. Evaluate model
print("MODEL EVALUATION")
print("================")

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

print("\nAccuracy:")
print(round(accuracy_score(y_test, y_pred), 4))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nModel training completed!")

from sklearn.model_selection import cross_val_score

# 10. Five-Fold Cross Validation
cv_scores = cross_val_score(
    model,
    X,
    y,
    cv=5,
    scoring="accuracy"
)

print("\n5-FOLD CROSS VALIDATION")
print("=======================")

print("Fold scores:", cv_scores.round(4))
print("Mean accuracy:", round(cv_scores.mean(), 4))
print("Standard deviation:", round(cv_scores.std(), 4))

# 11. Feature Importance

import pandas as pd

feature_names = (
    model.named_steps["preprocessor"]
    .get_feature_names_out()
)

importances = (
    model.named_steps["classifier"]
    .feature_importances_
)

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importances
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nFEATURE IMPORTANCE")
print("==================")
print(importance_df.to_string(index=False))

# Save results
importance_df.to_csv(
    "reports/feature_importance.csv",
    index=False
)
