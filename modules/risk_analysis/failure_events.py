import pandas as pd

FILE_PATH = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"


def failure_event_analysis():

    df = pd.read_csv(FILE_PATH)

    print("========== FAILURE EVENT ANALYSIS ==========")

    print("\n1. Total Failure Events:")
    print(df["Failure_Event_Count"].sum())

    print("\n2. Failure Events by Device Type:")
    print(
        df.groupby("Device_Type")["Failure_Event_Count"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n3. Failure Event Statistics:")
    print(df["Failure_Event_Count"].describe())

    print("\n4. Devices with Zero Failure Events:")
    print((df["Failure_Event_Count"] == 0).sum())

    print("\n5. Devices with More Than 3 Failure Events:")
    print((df["Failure_Event_Count"] > 3).sum())

    print("\nFailure Event Analysis Completed!")


if __name__ == "__main__":
    failure_event_analysis()