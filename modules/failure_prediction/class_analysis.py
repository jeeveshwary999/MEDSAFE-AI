import pandas as pd

file_path = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"

df = pd.read_csv(file_path)

print("========== CLASS ANALYSIS ==========")

# Average failure events for each class
print("\nFailure Events by Maintenance Class:")
print(df.groupby("Maintenance_Class")["Failure_Event_Count"].mean())

# Average downtime
print("\nAverage Downtime by Class:")
print(df.groupby("Maintenance_Class")["Downtime"].mean())

# Average maintenance cost
print("\nAverage Maintenance Cost by Class:")
print(df.groupby("Maintenance_Class")["Maintenance_Cost"].mean())

# Failure event distribution
print("\nFailure Event Distribution:")
print(pd.crosstab(
    df["Maintenance_Class"],
    df["Failure_Event_Count"]
))

# Device types in each class
print("\nDevice Type Distribution:")
print(pd.crosstab(
    df["Device_Type"],
    df["Maintenance_Class"]
))
