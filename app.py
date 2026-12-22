from flask import Flask, render_template, request
import pandas as pd
import joblib
import os
from datetime import datetime

app = Flask(__name__)

MODEL_PATH = "models/maintenance_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Run train_model.py first!")

model = joblib.load(MODEL_PATH)

# Create reports folder if it doesn't exist
os.makedirs("reports", exist_ok=True)

HISTORY_FILE = "reports/prediction_history.csv"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        device_data = {
            "Device_Type": request.form["device_type"],
            "Purchase_Date": request.form["purchase_date"],
            "Age": float(request.form["age"]),
            "Manufacturer": request.form["manufacturer"],
            "Model": request.form["device_model"],
            "Country": request.form["country"],
            "Maintenance_Cost": float(request.form["maintenance_cost"]),
            "Downtime": float(request.form["downtime"]),
            "Maintenance_Frequency": int(request.form["maintenance_frequency"]),
            "Failure_Event_Count": int(request.form["failure_count"])
        }

        input_df = pd.DataFrame([device_data])

        prediction = model.predict(input_df)[0]

        class_names = {
            1: "Class 1 - Low Maintenance Severity",
            2: "Class 2 - Medium Maintenance Severity",
            3: "Class 3 - High Maintenance Severity"
        }

        result = class_names.get(prediction, "Unknown Class")

        # Save prediction history
        history_data = device_data.copy()
        history_data["Predicted_Class"] = result
        history_data["Prediction_Time"] = datetime.now()

        history_df = pd.DataFrame([history_data])

        if os.path.exists(HISTORY_FILE):
            history_df.to_csv(
                HISTORY_FILE,
                mode="a",
                header=False,
                index=False
            )
        else:
            history_df.to_csv(HISTORY_FILE, index=False)

        return render_template("index.html", prediction=result)

    except (ValueError, KeyError) as error:
        return render_template(
            "index.html",
            prediction=f"Invalid input: {error}"
        )
@app.route("/dashboard")
def dashboard():

    from modules.failure_prediction.dashboard import get_dashboard_data

    data = get_dashboard_data()

    if data is None:
        return "No prediction history available. Make a prediction first."

    return render_template("dashboard.html", data=data)
if __name__ == "__main__":
    app.run(debug=True)