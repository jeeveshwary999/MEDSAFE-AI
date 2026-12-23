import pandas as pd
import os

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"

OUTPUT_PATH = "reports/smart_maintenance/device_health_scores.csv"


def calculate_device_health():

    print("========== DEVICE HEALTH INDICATOR ==========")

    # Step 1: Load dataset
    print("\nStep 1: Loading medical device dataset...")

    df = pd.read_csv(FILE_PATH)

    print("Dataset loaded successfully!")
    print("Total device records:", len(df))

    # Step 2: Select important features
    print("\nStep 2: Selecting maintenance indicators...")

    required_columns = [
        "Device_ID",
        "Device_Type",
        "Failure_Event_Count",
        "Downtime"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing dataset column: {column}")

    # Convert numerical columns
    df["Failure_Event_Count"] = pd.to_numeric(
        df["Failure_Event_Count"], errors="coerce"
    )

    df["Downtime"] = pd.to_numeric(
        df["Downtime"], errors="coerce"
    )

    df = df.dropna(subset=[
        "Failure_Event_Count",
        "Downtime"
    ]).copy()

    # Step 3: Calculate relative rankings
    print("\nStep 3: Calculating maintenance indicators...")

    failure_rank = df["Failure_Event_Count"].rank(pct=True)

    downtime_rank = df["Downtime"].rank(pct=True)

    # Step 4: Calculate indicative score
    print("\nStep 4: Calculating device condition score...")

    df["Device_Health_Score"] = (
        100 - (
            (failure_rank * 0.60) +
            (downtime_rank * 0.40)
        ) * 100
    )

    df["Device_Health_Score"] = (
        df["Device_Health_Score"].round(2)
    )

    # Step 5: Assign relative maintenance categories
    def classify_device(score):

        if score >= 70:
            return "Lower Recorded Maintenance Burden"

        elif score >= 40:
            return "Moderate Recorded Maintenance Burden"

        else:
            return "Higher Recorded Maintenance Burden"

    df["Maintenance_Condition"] = (
        df["Device_Health_Score"].apply(classify_device)
    )

    # Step 6: Save results
    print("\nStep 5: Saving device health report...")

    os.makedirs("reports/smart_maintenance", exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    print("\n========== DEVICE HEALTH SUMMARY ==========")

    print("Total records analysed:", len(df))

    print("\nMaintenance Condition Distribution:")

    print(df["Maintenance_Condition"].value_counts())

    print("\nSample Device Health Results:")

    print(
        df[
            [
                "Device_ID",
                "Device_Type",
                "Failure_Event_Count",
                "Downtime",
                "Device_Health_Score",
                "Maintenance_Condition"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nDevice Health Analysis Completed!")

    print("Report saved:", OUTPUT_PATH)


if __name__ == "__main__":
    calculate_device_health()