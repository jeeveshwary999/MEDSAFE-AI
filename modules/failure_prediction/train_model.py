import os
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    accuracy_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Create folders if they do not exist
os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Load dataset
file_path = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"
df = pd.read_csv(file_path)

print("========== MEDSAFE AI ==========")
print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)

# Target column
target = "Maintenance_Class"

# Remove unnecessary columns
X = df.drop(columns=[
    target,
    "Device_ID",
    "Maintenance_Report"
])

y = df[target]

# Identify column types
categorical_cols = X.select_dtypes(include=["object"]).columns.tolist()
numerical_cols = X.select_dtypes(include=["number"]).columns.tolist()

# Numerical preprocessing
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

# Categorical preprocessing
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine preprocessing
preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numerical_cols),
    ("cat", categorical_pipeline, categorical_cols)
])

# Random Forest model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
print("\nTraining model...")
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Model evaluation
print("\n========== MODEL RESULTS ==========")

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

print("\n========== CONFUSION MATRIX ==========")
print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

disp.plot(cmap="Blues")
plt.title("MEDSAFE AI - Confusion Matrix")
plt.tight_layout()
plt.savefig("reports/confusion_matrix.png")
plt.close()

# Feature Importance
classifier = model.named_steps["classifier"]

feature_names = model.named_steps[
    "preprocessor"
].get_feature_names_out()

importance = pd.DataFrame({
    "Feature": feature_names,
    "Importance": classifier.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n========== TOP 10 IMPORTANT FEATURES ==========")
print(importance.head(10).to_string(index=False))

# Feature importance graph
importance.head(10).sort_values(
    by="Importance"
).plot(
    x="Feature",
    y="Importance",
    kind="barh",
    legend=False
)

plt.title("MEDSAFE AI - Top 10 Feature Importance")
plt.xlabel("Importance")
plt.tight_layout()
plt.savefig("reports/feature_importance.png")
plt.close()

# Save trained model
joblib.dump(model, "models/maintenance_model.pkl")

print("\n========== COMPLETED ==========")
print("Model saved successfully!")
print("Model: models/maintenance_model.pkl")
print("Confusion Matrix: reports/confusion_matrix.png")
print("Feature Importance: reports/feature_importance.png")