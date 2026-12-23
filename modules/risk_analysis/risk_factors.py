import pandas as pd

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"


def risk_factor_analysis():

    df = pd.read_csv(FILE_PATH)

    print("========== RISK FACTOR ANALYSIS ==========")

    print("\n1. Risk Analysis by Device Type:")
    print(
        df.groupby("Device_Type")[
            ["Failure_Event_Count", "Downtime", "Maintenance_Cost"]
        ].mean().round(2)
    )

    print("\n2. Risk Analysis by Maintenance Class:")
    print(
        df.groupby("Maintenance_Class")[
            ["Failure_Event_Count", "Downtime", "Maintenance_Cost"]
        ].mean().round(2)
    )

    print("\n3. Numerical Factor Correlation:")
    print(
        df[
            ["Age", "Failure_Event_Count", "Downtime",
             "Maintenance_Cost", "Maintenance_Frequency"]
        ].corr().round(2)
    )

    print("\nRisk Factor Analysis Completed!")


if __name__ == "__main__":
    risk_factor_analysis()