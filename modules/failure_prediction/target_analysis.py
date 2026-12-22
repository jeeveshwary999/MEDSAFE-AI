import pandas as pd

file_path = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"

df = pd.read_csv(file_path)

print("Dataset Shape:", df.shape)

print("\nAvailable Columns:")
print(df.columns.tolist())

print("\nMaintenance Class Distribution:")
print(df["Maintenance_Class"].value_counts())

print("\nMaintenance Class Percentages:")
print(df["Maintenance_Class"].value_counts(normalize=True) * 100)

print("\nFailure Event Count:")
print(df["Failure_Event_Count"].describe())

print("\nDevice Type Distribution:")
print(df["Device_Type"].value_counts())
