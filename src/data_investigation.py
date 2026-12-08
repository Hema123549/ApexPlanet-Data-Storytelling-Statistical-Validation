import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "ApexPlanet_DataAnalytics_Dataset.xlsx"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_excel(DATA_PATH)

print("\n========== DATASET OVERVIEW ==========")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\n========== DATA TYPES ==========")
print(df.dtypes)

print("\n========== MISSING VALUES ==========")
missing = df.isnull().sum().reset_index()
missing.columns = ["Column", "Missing_Count"]
missing.to_csv(OUTPUT_DIR / "missing_values_report.csv", index=False)
print(missing)

print("\n========== DUPLICATE RECORDS ==========")
print("Duplicate rows:", df.duplicated().sum())

print("\n========== NUMERICAL SUMMARY ==========")
print(df.describe().T)

print("\n========== CATEGORICAL SUMMARY ==========")
for column in df.select_dtypes(include="object").columns:
    print(f"\n{column}:")
    print(df[column].value_counts().head(10))

print("\n========== DATE ANALYSIS ==========")
if "Order_Date" in df.columns:
    dates = pd.to_datetime(df["Order_Date"], errors="coerce")
    print("Earliest date:", dates.min())
    print("Latest date:", dates.max())
    print("Invalid dates:", dates.isna().sum())

print("\nInvestigation completed successfully!")