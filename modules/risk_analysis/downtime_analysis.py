import pandas as pd

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"


def downtime_analysis():

    df = pd.read_csv(FILE_PATH)

    print("========== DOWNTIME ANALYSIS ==========")

    print("\n1. Total Downtime:")
    print(df["Downtime"].sum())

    print("\n2. Average Downtime:")
    print(df["Downtime"].mean())

    print("\n3. Downtime by Device Type:")
    print(
        df.groupby("Device_Type")["Downtime"]
        .mean()
        .sort_values(ascending=False)
    )

    print("\n4. Downtime by Maintenance Class:")
    print(
        df.groupby("Maintenance_Class")["Downtime"]
        .mean()
    )

    print("\n5. Maximum Downtime:")
    print(df["Downtime"].max())

    print("\n6. Minimum Downtime:")
    print(df["Downtime"].min())

    print("\nDowntime Analysis Completed!")


if __name__ == "__main__":
    downtime_analysis()