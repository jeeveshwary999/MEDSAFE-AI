import pandas as pd

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"


def cost_analysis():

    df = pd.read_csv(FILE_PATH)

    print("========== MAINTENANCE COST ANALYSIS ==========")

    print("\n1. Total Maintenance Cost:")
    print(df["Maintenance_Cost"].sum())

    print("\n2. Average Maintenance Cost:")
    print(df["Maintenance_Cost"].mean())

    print("\n3. Maintenance Cost by Device Type:")
    print(
        df.groupby("Device_Type")["Maintenance_Cost"]
        .mean()
        .sort_values(ascending=False)
    )

    print("\n4. Maintenance Cost by Maintenance Class:")
    print(
        df.groupby("Maintenance_Class")["Maintenance_Cost"]
        .mean()
    )

    print("\n5. Maximum Maintenance Cost:")
    print(df["Maintenance_Cost"].max())

    print("\n6. Minimum Maintenance Cost:")
    print(df["Maintenance_Cost"].min())

    print("\nMaintenance Cost Analysis Completed!")


if __name__ == "__main__":
    cost_analysis()