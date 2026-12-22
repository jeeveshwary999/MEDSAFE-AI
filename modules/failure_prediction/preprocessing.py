import pandas as pd
import os

# Dataset path
FILE_PATH = "data/DEVICE_MAINTENANCE/Medical_Device_Failure_dataset.csv"


def load_dataset(file_path):
    """Load medical device dataset."""

    try:
        df = pd.read_csv(file_path)

        print("\nDataset loaded successfully!")
        print("Number of Rows:", df.shape[0])
        print("Number of Columns:", df.shape[1])

        return df

    except FileNotFoundError:
        print("Error: Dataset file not found!")
        return None

    except Exception as e:
        print("Error:", e)
        return None


def inspect_dataset(df):
    """Inspect dataset information."""

    print("\n========== FIRST 5 ROWS ==========")
    print(df.head())

    print("\n========== COLUMN NAMES ==========")
    for column in df.columns:
        print(column)

    print("\n========== DATA TYPES ==========")
    print(df.dtypes)

    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    print("\n========== DUPLICATE ROWS ==========")
    print(df.duplicated().sum())

    print("\n========== STATISTICAL SUMMARY ==========")
    print(df.describe(include="all"))


def clean_dataset(df):
    """Clean the dataset."""

    print("\n========== DATA CLEANING ==========")

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove completely empty rows
    df = df.dropna(how="all")

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Handle missing numerical values
    for column in df.select_dtypes(include="number").columns:
        df[column] = df[column].fillna(df[column].median())

    # Handle missing categorical values
    for column in df.select_dtypes(include="object").columns:
        if df[column].isnull().any():
            df[column] = df[column].fillna("Unknown")

    print("Dataset cleaning completed!")
    print("Final Dataset Shape:", df.shape)

    return df


def save_dataset(df):
    """Save cleaned dataset."""

    output_path = "data/DEVICE_MAINTENANCE/cleaned_medical_device.csv"

    df.to_csv(output_path, index=False)

    print("\nCleaned dataset saved successfully!")
    print("File:", output_path)


if __name__ == "__main__":

    df = load_dataset(FILE_PATH)

    if df is not None:

        inspect_dataset(df)

        cleaned_df = clean_dataset(df)

        save_dataset(cleaned_df)

        print("\n========== CLEANED DATASET ==========")
        print(cleaned_df.head())
