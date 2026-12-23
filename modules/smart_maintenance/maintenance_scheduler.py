import pandas as pd
import os
from datetime import datetime, timedelta

FILE_PATH = "reports/smart_maintenance/maintenance_recommendations.csv"

OUTPUT_PATH = "reports/smart_maintenance/maintenance_schedule.csv"


def generate_schedule():

    print("========== SMART MAINTENANCE SCHEDULER ==========")

    # Step 1: Load recommendation report
    print("\nStep 1: Loading recommendation report...")

    if not os.path.exists(FILE_PATH):
        print("Recommendation report not found!")
        return

    df = pd.read_csv(FILE_PATH)

    print("Report loaded successfully!")
    print("Total device records:", len(df))

    # Step 2: Define prototype review intervals
    print("\nStep 2: Defining review intervals...")

    review_days = {
        "High Review Priority": 1,
        "Medium Review Priority": 7,
        "Low Review Priority": 30
    }

    # Step 3: Generate review dates
    print("\nStep 3: Generating review schedules...")

    today = datetime.now().date()

    df["Review_Interval_Days"] = (
        df["Maintenance_Priority"].map(review_days)
    )

    df["Suggested_Review_Date"] = df[
        "Review_Interval_Days"
    ].apply(
        lambda days: (
            today + timedelta(days=int(days))
        ).strftime("%Y-%m-%d")
    )

    df["Schedule_Status"] = "Pending Review"

    df["Schedule_Created_Date"] = today.strftime("%Y-%m-%d")

    # Step 4: Sort schedule by priority
    print("\nStep 4: Organizing review schedule...")

    priority_order = {
        "High Review Priority": 1,
        "Medium Review Priority": 2,
        "Low Review Priority": 3
    }

    df["Priority_Order"] = (
        df["Maintenance_Priority"].map(priority_order)
    )

    df = df.sort_values(
        by=["Priority_Order", "Suggested_Review_Date"]
    )

    df = df.drop(columns=["Priority_Order"])

    # Step 5: Save schedule
    print("\nStep 5: Saving maintenance schedule...")

    os.makedirs("reports/smart_maintenance", exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    # Step 6: Display summary
    print("\n========== SCHEDULE SUMMARY ==========")

    print("\nRecords by Review Priority:")

    print(df["Maintenance_Priority"].value_counts())

    print("\nSample Review Schedule:")

    print(
        df[
            [
                "Device_ID",
                "Device_Type",
                "Maintenance_Priority",
                "Suggested_Review_Date",
                "Schedule_Status"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nMaintenance Scheduling Completed!")

    print("Schedule saved:", OUTPUT_PATH)


if __name__ == "__main__":
    generate_schedule()