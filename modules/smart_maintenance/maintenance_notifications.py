import pandas as pd
import os
from datetime import date

FILE_PATH = "reports/smart_maintenance/maintenance_schedule.csv"

OUTPUT_PATH = "reports/smart_maintenance/maintenance_reminders.csv"


def generate_notifications():

    print("========== MAINTENANCE NOTIFICATIONS ==========")

    # Step 1: Load schedule
    print("\nStep 1: Loading maintenance schedule...")

    if not os.path.exists(FILE_PATH):
        print("Maintenance schedule not found!")
        print("Run maintenance_scheduler.py first.")
        return

    df = pd.read_csv(FILE_PATH)

    print("Schedule loaded successfully!")
    print("Total records:", len(df))

    # Step 2: Check required columns
    print("\nStep 2: Checking schedule information...")

    required_columns = [
        "Device_ID",
        "Device_Type",
        "Maintenance_Priority",
        "Suggested_Review_Date"
    ]

    for column in required_columns:
        if column not in df.columns:
            print("Missing column:", column)
            return

    # Step 3: Calculate reminder status
    print("\nStep 3: Checking review dates...")

    df["Suggested_Review_Date"] = pd.to_datetime(
        df["Suggested_Review_Date"],
        errors="coerce"
    ).dt.date

    today = date.today()

    def get_reminder_status(review_date):

        if pd.isna(review_date):
            return "Date Missing"

        days_remaining = (review_date - today).days

        if days_remaining < 0:
            return "Overdue - Review Required"

        elif days_remaining == 0:
            return "Due Today"

        elif days_remaining <= 7:
            return "Upcoming Review"

        else:
            return "Scheduled"

    df["Reminder_Status"] = (
        df["Suggested_Review_Date"].apply(get_reminder_status)
    )

    # Step 4: Generate reminder messages
    print("\nStep 4: Generating reminder messages...")

    def get_message(status):

        messages = {
            "Overdue - Review Required":
                "Review date has passed. Check the maintenance record.",

            "Due Today":
                "Maintenance review is scheduled for today.",

            "Upcoming Review":
                "Maintenance review is approaching.",

            "Scheduled":
                "Maintenance review is scheduled for a future date.",

            "Date Missing":
                "Review date is unavailable. Check the schedule."
        }

        return messages[status]

    df["Reminder_Message"] = (
        df["Reminder_Status"].apply(get_message)
    )

    df["Reminder_Generated_Date"] = today.strftime("%Y-%m-%d")

    # Step 5: Save reminder report
    print("\nStep 5: Saving reminder report...")

    os.makedirs("reports/smart_maintenance", exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    # Step 6: Display summary
    print("\n========== REMINDER SUMMARY ==========")

    print("Total records:", len(df))

    print("\nReminder Distribution:")

    print(df["Reminder_Status"].value_counts())

    print("\nSample Reminder Records:")

    print(
        df[
            [
                "Device_ID",
                "Device_Type",
                "Maintenance_Priority",
                "Suggested_Review_Date",
                "Reminder_Status",
                "Reminder_Message"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nMaintenance Notifications Generated Successfully!")

    print("Report saved:", OUTPUT_PATH)


if __name__ == "__main__":
    generate_notifications()