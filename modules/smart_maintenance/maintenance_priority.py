import pandas as pd
import os

FILE_PATH = "reports/smart_maintenance/device_health_scores.csv"

OUTPUT_PATH = "reports/smart_maintenance/maintenance_priority.csv"


def classify_priority():

    print("========== MAINTENANCE PRIORITY CLASSIFICATION ==========")

    # Step 1: Load device health report
    print("\nStep 1: Loading device health report...")

    if not os.path.exists(FILE_PATH):
        print("Device health report not found!")
        return

    df = pd.read_csv(FILE_PATH)

    print("Report loaded successfully!")

    # Step 2: Check required column
    print("\nStep 2: Checking health scores...")

    if "Device_Health_Score" not in df.columns:
        print("Device health score column is missing!")
        return

    # Step 3: Classify maintenance priority
    print("\nStep 3: Classifying maintenance priorities...")

    def get_priority(score):

        if score < 40:
            return "High Review Priority"

        elif score < 70:
            return "Medium Review Priority"

        else:
            return "Low Review Priority"

    df["Maintenance_Priority"] = (
        df["Device_Health_Score"].apply(get_priority)
    )

    # Step 4: Generate priority reasons
    print("\nStep 4: Generating priority reasons...")

    def get_reason(row):

        reasons = []

        if row["Failure_Event_Count"] >= 4:
            reasons.append("Elevated recorded failure events")

        if row["Downtime"] >= 21.75:
            reasons.append("Elevated recorded downtime")

        if not reasons:
            reasons.append("Priority based on relative health score")

        return ", ".join(reasons)

    df["Priority_Reason"] = df.apply(get_reason, axis=1)

    # Step 5: Sort by priority
    print("\nStep 5: Sorting maintenance records...")

    priority_order = {
        "High Review Priority": 1,
        "Medium Review Priority": 2,
        "Low Review Priority": 3
    }

    df["Priority_Order"] = (
        df["Maintenance_Priority"].map(priority_order)
    )

    df = df.sort_values(
        by=["Priority_Order", "Device_Health_Score"]
    )

    df = df.drop(columns=["Priority_Order"])

    # Step 6: Save report
    print("\nStep 6: Saving priority report...")

    os.makedirs("reports/smart_maintenance", exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    print("\n========== PRIORITY SUMMARY ==========")

    print(df["Maintenance_Priority"].value_counts())

    print("\nSample Maintenance Priority Records:")

    print(
        df[
            [
                "Device_ID",
                "Device_Type",
                "Device_Health_Score",
                "Maintenance_Priority",
                "Priority_Reason"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nMaintenance Priority Classification Completed!")

    print("Report saved:", OUTPUT_PATH)


if __name__ == "__main__":
    classify_priority()