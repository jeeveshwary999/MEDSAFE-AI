import pandas as pd
import os

FILE_PATH = "reports/smart_maintenance/maintenance_priority.csv"

OUTPUT_PATH = "reports/smart_maintenance/maintenance_recommendations.csv"


def generate_recommendations():

    print("========== SMART MAINTENANCE RECOMMENDATIONS ==========")

    # Step 1: Load priority report
    print("\nStep 1: Loading maintenance priority report...")

    if not os.path.exists(FILE_PATH):
        print("Priority report not found!")
        return

    df = pd.read_csv(FILE_PATH)

    print("Report loaded successfully!")
    print("Total device records:", len(df))

    # Step 2: Generate recommendations
    print("\nStep 2: Generating recommendations...")

    def recommend(row):

        priority = row["Maintenance_Priority"]

        if priority == "High Review Priority":

            return (
                "Arrange prompt review by qualified biomedical "
                "engineering staff. Review recorded failure events, "
                "downtime and service history."
            )

        elif priority == "Medium Review Priority":

            return (
                "Arrange a scheduled maintenance-history review "
                "according to the manufacturer's documentation "
                "and hospital maintenance policy."
            )

        else:

            return (
                "Continue routine maintenance monitoring and "
                "maintain service records according to the "
                "manufacturer's schedule."
            )

    df["Maintenance_Recommendation"] = df.apply(
        recommend,
        axis=1
    )

    # Step 3: Add review instructions
    print("\nStep 3: Adding review information...")

    df["Review_Note"] = (
        "Prototype recommendation only. Final maintenance "
        "decisions must be made by qualified biomedical "
        "engineering staff."
    )

    # Step 4: Save report
    print("\nStep 4: Saving recommendation report...")

    os.makedirs("reports/smart_maintenance", exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    # Step 5: Display summary
    print("\n========== RECOMMENDATION SUMMARY ==========")

    print("\nRecommendations by Priority:")

    print(
        df["Maintenance_Priority"].value_counts()
    )

    print("\nSample Recommendations:")

    print(
        df[
            [
                "Device_ID",
                "Device_Type",
                "Maintenance_Priority",
                "Maintenance_Recommendation"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nSmart Maintenance Recommendations Completed!")

    print("Report saved:", OUTPUT_PATH)


if __name__ == "__main__":
    generate_recommendations()