import pandas as pd
import os

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"

OUTPUT_PATH = "reports/smart_maintenance/maintenance_history.csv"


def generate_maintenance_history():

    print("========== MAINTENANCE HISTORY ANALYSIS ==========")

    # Step 1: Load dataset
    print("\nStep 1: Loading device records...")

    if not os.path.exists(FILE_PATH):
        print("Dataset not found!")
        return

    df = pd.read_csv(FILE_PATH)

    print("Dataset loaded successfully!")
    print("Total records:", len(df))

    # Step 2: Select available history columns
    print("\nStep 2: Extracting maintenance information...")

    preferred_columns = [
        "Device_ID",
        "Device_Type",
        "Manufacturer",
        "Age",
        "Maintenance_Frequency",
        "Failure_Event_Count",
        "Downtime",
        "Maintenance_Cost",
        "Maintenance_Class",
        "Maintenance_Report"
    ]

    history_columns = [
        column for column in preferred_columns
        if column in df.columns
    ]

    history = df[history_columns].copy()

    history.insert(
        0,
        "History_Record_ID",
        range(1, len(history) + 1)
    )

    # Step 3: Add record status
    print("\nStep 3: Organizing maintenance history...")

    history["Record_Type"] = "Historical Dataset Record"

    # Step 4: Save history
    print("\nStep 4: Saving maintenance history...")

    os.makedirs("reports/smart_maintenance", exist_ok=True)

    history.to_csv(OUTPUT_PATH, index=False)

    # Step 5: Display summary
    print("\n========== MAINTENANCE HISTORY SUMMARY ==========")

    print("Total history records:", len(history))

    if "Device_Type" in history.columns:
        print("\nRecords by Device Type:")
        print(history["Device_Type"].value_counts())

    if "Failure_Event_Count" in history.columns:
        print("\nTotal Recorded Failure Events:")
        print(history["Failure_Event_Count"].sum())

    if "Maintenance_Cost" in history.columns:
        print("\nAverage Recorded Maintenance Cost:")
        print(round(history["Maintenance_Cost"].mean(), 2))

    print("\nSample Maintenance History:")

    print(history.head(10).to_string(index=False))

    print("\nMaintenance History Analysis Completed!")

    print("Report saved:", OUTPUT_PATH)


if __name__ == "__main__":
    generate_maintenance_history()