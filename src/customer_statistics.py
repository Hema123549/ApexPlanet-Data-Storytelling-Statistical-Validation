import pandas as pd

df = pd.read_excel(
    "data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx"
)

df = df.dropna(
    subset=["Customer_ID", "Gender", "Total_Sales"]
)

gender_counts = df.groupby("Customer_ID")["Gender"].nunique()
valid_ids = gender_counts[gender_counts == 1].index

df = df[df["Customer_ID"].isin(valid_ids)]

customer_data = df.groupby("Customer_ID").agg(
    Gender=("Gender", "first"),
    Total_Sales=("Total_Sales", "sum")
).reset_index()

print("\nCUSTOMER-LEVEL DESCRIPTIVE STATISTICS")
print("-" * 45)

print(customer_data.groupby("Gender")["Total_Sales"].agg(
    ["count", "mean", "std"]
).round(2))