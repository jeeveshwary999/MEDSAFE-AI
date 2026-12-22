import pandas as pd
import os

HISTORY_FILE = "reports/prediction_history.csv"

def get_dashboard_data():

    if not os.path.exists(HISTORY_FILE):
        return None

    df = pd.read_csv(HISTORY_FILE)

    total_devices = len(df)

    class_counts = df["Predicted_Class"].value_counts()

    device_counts = df["Device_Type"].value_counts()

    return {
        "total_devices": total_devices,
        "class_counts": class_counts.to_dict(),
        "device_counts": device_counts.to_dict(),
        "history": df.tail(10).to_dict(orient="records")
    }


if __name__ == "__main__":

    data = get_dashboard_data()

    if data:
        print("========== MEDSAFE AI DASHBOARD ==========")
        print("Total Devices Analysed:", data["total_devices"])
        print("\nMaintenance Class Distribution:")
        print(data["class_counts"])
        print("\nDevice Type Distribution:")
        print(data["device_counts"])
        print("\nRecent Predictions:")
        print(pd.DataFrame(data["history"]))
    else:
        print("No prediction history available.")