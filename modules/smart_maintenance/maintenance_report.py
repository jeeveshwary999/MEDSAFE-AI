import pandas as pd
import os

BASE_PATH = "reports/smart_maintenance"

HEALTH_FILE = f"{BASE_PATH}/device_health_scores.csv"
PRIORITY_FILE = f"{BASE_PATH}/maintenance_priority.csv"
RECOMMENDATION_FILE = f"{BASE_PATH}/maintenance_recommendations.csv"
SCHEDULE_FILE = f"{BASE_PATH}/maintenance_schedule.csv"

OUTPUT_FILE = f"{BASE_PATH}/smart_maintenance_summary.csv"


def generate_report():

    print("========== SMART MAINTENANCE REPORT ==========")

    print("\nStep 1: Loading reports...")

    files = [
        HEALTH_FILE,
        PRIORITY_FILE,
        RECOMMENDATION_FILE,
        SCHEDULE_FILE
    ]

    for file in files:
        if not os.path.exists(file):
            print("Required report missing:", file)
            print("Generate the missing report before continuing.")
            return

    health = pd.read_csv(HEALTH_FILE)
    priority = pd.read_csv(PRIORITY_FILE)
    recommendations = pd.read_csv(RECOMMENDATION_FILE)
    schedule = pd.read_csv(SCHEDULE_FILE)

    print("All reports loaded successfully!")

    print("\nStep 2: Preparing summary...")

    report = health[
        [
            "Device_ID",
            "Device_Type",
            "Device_Health_Score",
            "Maintenance_Condition"
        ]
    ].merge(
        priority[
            ["Device_ID", "Maintenance_Priority", "Priority_Reason"]
        ],
        on="Device_ID",
        how="left"
    ).merge(
        recommendations[
            ["Device_ID", "Maintenance_Recommendation"]
        ],
        on="Device_ID",
        how="left"
    ).merge(
        schedule[
            ["Device_ID", "Suggested_Review_Date", "Schedule_Status"]
        ],
        on="Device_ID",
        how="left"
    )

    print("Summary prepared!")

    print("\nStep 3: Saving final report...")

    os.makedirs(BASE_PATH, exist_ok=True)

    report.to_csv(OUTPUT_FILE, index=False)

    print("\n========== FINAL SUMMARY ==========")

    print("Total devices:", len(report))

    print("\nPriority Distribution:")

    print(report["Maintenance_Priority"].value_counts())

    print("\nSample Report:")

    print(report.head(10).to_string(index=False))

    print("\nSmart Maintenance Report Generated Successfully!")

    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_report()