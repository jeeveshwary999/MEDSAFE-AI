import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt
import numpy as np
import os

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"
MODEL_PATH = "models/maintenance_model.pkl"


def explain_model():

    print("========== EXPLAINABLE AI ANALYSIS ==========", flush=True)

    # Step 1: Load dataset
    print("\nStep 1: Loading dataset...", flush=True)

    df = pd.read_csv(FILE_PATH)

    print("Dataset loaded successfully!", flush=True)

    # Step 2: Load trained model
    print("\nStep 2: Loading trained model...", flush=True)

    model = joblib.load(MODEL_PATH)

    print("Model loaded successfully!", flush=True)

    # Step 3: Prepare data
    print("\nStep 3: Preparing data...", flush=True)

    X = df.drop(columns=[
        "Maintenance_Class",
        "Device_ID",
        "Maintenance_Report"
    ])

    sample = X.sample(min(30, len(X)), random_state=42)

    # Step 4: Extract pipeline components
    print("\nStep 4: Processing features...", flush=True)

    preprocessor = model.named_steps["preprocessor"]
    classifier = model.named_steps["classifier"]

    transformed_data = preprocessor.transform(sample)

    if hasattr(transformed_data, "toarray"):
        transformed_data = transformed_data.toarray()

    transformed_data = np.asarray(
        transformed_data,
        dtype=np.float64
    )

    feature_names = preprocessor.get_feature_names_out()

    print("Feature processing completed!", flush=True)

    # Step 5: Create SHAP background data
    print("\nStep 5: Running Interventional SHAP...", flush=True)

    background = transformed_data[
        :min(20, len(transformed_data))
    ]

    explainer = shap.TreeExplainer(
        classifier,
        data=background,
        feature_perturbation="interventional",
        model_output="probability"
    )

    shap_values = explainer.shap_values(
        transformed_data,
        check_additivity=False
    )

    print("SHAP values calculated!", flush=True)

    # Step 6: Handle SHAP output
    if isinstance(shap_values, list):

        values = shap_values[0]

    elif isinstance(shap_values, np.ndarray) and len(shap_values.shape) == 3:

        values = shap_values[:, :, 0]

    else:

        values = shap_values

    if not np.isfinite(values).all():
        raise ValueError("SHAP returned invalid numerical values.")

    print("SHAP values processed!", flush=True)

    # Step 7: Create reports folder
    print("\nStep 7: Generating SHAP graph...", flush=True)

    os.makedirs("reports/risk_analysis", exist_ok=True)

    # Generate summary plot
    shap.summary_plot(
        values,
        transformed_data,
        feature_names=feature_names,
        max_display=15,
        show=False
    )

    plt.title("MEDSAFE AI - SHAP Feature Importance")

    plt.tight_layout()

    plt.savefig(
        "reports/risk_analysis/shap_summary.png",
        bbox_inches="tight",
        dpi=300
    )

    plt.close()

    print("\nSHAP analysis completed successfully!", flush=True)

    print(
        "Graph saved: reports/risk_analysis/shap_summary.png",
        flush=True
    )


if __name__ == "__main__":
    explain_model()