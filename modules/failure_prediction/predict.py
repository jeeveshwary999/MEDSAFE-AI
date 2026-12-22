import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/maintenance_model.pkl")


def predict_device(device_details):

    # Convert input into DataFrame
    input_data = pd.DataFrame([device_details])

    # Predict maintenance class
    prediction = model.predict(input_data)

    result = prediction[0]

    # Display result
    class_names = {
        1: "Class 1 - Low Maintenance Severity",
        2: "Class 2 - Medium Maintenance Severity",
        3: "Class 3 - High Maintenance Severity"
    }

    return class_names.get(result, "Unknown Class")


if __name__ == "__main__":

    device = {
        "Device_Type": "Infusion Pump",
        "Purchase_Date": "2022-01-15",
        "Age": 4,
        "Manufacturer": "ABC",
        "Model": "IP100",
        "Country": "India",
        "Maintenance_Cost": 5000,
        "Downtime": 10,
        "Maintenance_Frequency": 3,
        "Failure_Event_Count": 2
    }

    result = predict_device(device)

    print("\n========== MEDSAFE AI PREDICTION ==========")
    print("Device Type: Infusion Pump")
    print("Predicted Result:", result)
