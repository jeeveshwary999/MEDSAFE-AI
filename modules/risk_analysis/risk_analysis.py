import pandas as pd
import os

# Dataset location
FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"


def load_dataset():
    if not os.path.exists(FILE_PATH):
        print("Dataset file not found!")
        return None

    df = pd.read_csv(FILE_PATH)
    print("Dataset loaded successfully!")
    return df


def failure_history_analysis(df):

    print("\n========== FAILURE HISTORY ANALYSIS ==========")

    print("\nTotal Device Records:", len(df))

    print("\nFailure Events by Device Type:")
    print(
        df.groupby("Device_Type")["Failure_Event_Count"]
        .sum()
    )

    print("\nAverage Failure Events:")
    print(df["Failure_Event_Count"].mean())

    print("\nMaintenance Class Distribution:")
    print(df["Maintenance_Class"].value_counts().sort_index())

    print("\nAverage Downtime:")
    print(df["Downtime"].mean())

    print("\nAverage Maintenance Cost:")
    print(df["Maintenance_Cost"].mean())


if __name__ == "__main__":

    df = load_dataset()

    if df is not None:
        failure_history_analysis(df)