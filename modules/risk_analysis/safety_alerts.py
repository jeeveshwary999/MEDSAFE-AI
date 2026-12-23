import pandas as pd
import os

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"

OUTPUT_PATH = "reports/risk_analysis/maintenance_review_alerts.csv"


def generate_safety_alerts():

    print("========== MEDICAL DEVICE MAINTENANCE ALERTS ==========")

    # Step 1: Load dataset
    print("\nStep 1: Loading dataset...")

    if not os.path.exists(FILE_PATH):
        print("Dataset not found!")
        return

    df = pd.read_csv(FILE_PATH)

    print("Dataset loaded successfully!")
    print("Total device records:", len(df))

    # Step 2: Calculate review thresholds
    print("\nStep 2: Calculating review thresholds...")

    columns = [
        "Failure_Event_Count",
        "Downtime",
        "Maintenance_Cost"
    ]

    for column in columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    thresholds = df[columns].quantile(0.90)

    print("\nReview thresholds:")
    print(thresholds)

    # Step 3: Identify records requiring review
    print("\nStep 3: Identifying maintenance review records...")

    failure_condition = (
        df["Failure_Event_Count"] >= thresholds["Failure_Event_Count"]
    )

    downtime_condition = (
        df["Downtime"] >= thresholds["Downtime"]
    )

    cost_condition = (
        df["Maintenance_Cost"] >= thresholds["Maintenance_Cost"]
    )

    alerts = df[
        failure_condition |
        downtime_condition |
        cost_condition
    ].copy()

    # Step 4: Generate review reasons
    print("\nStep 4: Generating review reasons...")

    def get_reason(row):

        reasons = []

        if row["Failure_Event_Count"] >= thresholds["Failure_Event_Count"]:
            reasons.append("Elevated recorded failure events")

        if row["Downtime"] >= thresholds["Downtime"]:
            reasons.append("Elevated recorded downtime")

        if row["Maintenance_Cost"] >= thresholds["Maintenance_Cost"]:
            reasons.append("Elevated recorded maintenance cost")

        return ", ".join(reasons)

    alerts["Review_Reason"] = alerts.apply(get_reason, axis=1)

    alerts["Alert_Status"] = "Maintenance Review Required"

    # Step 5: Save results
    print("\nStep 5: Saving maintenance alerts...")

    os.makedirs("reports/risk_analysis", exist_ok=True)

    alerts.to_csv(OUTPUT_PATH, index=False)

    print("\n========== ALERT SUMMARY ==========")

    print("Total device records:", len(df))
    print("Records flagged for review:", len(alerts))
    print("Records not flagged:", len(df) - len(alerts))

    print("\nSample maintenance alerts:")

    print(
        alerts[
            [
                "Device_Type",
                "Failure_Event_Count",
                "Downtime",
                "Maintenance_Cost",
                "Review_Reason"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nMaintenance alert analysis completed!")

    print("Report saved:", OUTPUT_PATH)


if __name__ == "__main__":
    generate_safety_alerts()