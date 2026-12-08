import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output directory
os.makedirs("outputs/charts", exist_ok=True)

# Load dataset
df = pd.read_excel(
    "data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx"
)

# Remove missing values
df = df.dropna(
    subset=["Customer_ID", "Gender", "Total_Sales"]
)

# Identify customers with consistent gender records
gender_counts = df.groupby("Customer_ID")["Gender"].nunique()

valid_ids = gender_counts[gender_counts == 1].index

df = df[df["Customer_ID"].isin(valid_ids)]

# Aggregate total spending per customer
customer_data = df.groupby("Customer_ID").agg(
    Gender=("Gender", "first"),
    Total_Sales=("Total_Sales", "sum")
).reset_index()

# Set visual theme
sns.set_theme(style="whitegrid")

# 1. Average Spending by Gender
plt.figure(figsize=(8, 6))

sns.barplot(
    data=customer_data,
    x="Gender",
    y="Total_Sales",
    errorbar=("ci", 95)
)

plt.title("Average Customer Spending by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Total Spending (Rs.)")

plt.tight_layout()
plt.savefig(
    "outputs/charts/average_sales_by_gender.png",
    dpi=300
)
plt.close()

# 2. Customer Spending Distribution by Gender
plt.figure(figsize=(8, 6))

sns.boxplot(
    data=customer_data,
    x="Gender",
    y="Total_Sales"
)

plt.title("Customer Spending Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Total Spending (Rs.)")

plt.tight_layout()
plt.savefig(
    "outputs/charts/sales_distribution_by_gender.png",
    dpi=300
)
plt.close()

# 3. Customer Spending Histogram
plt.figure(figsize=(9, 6))

sns.histplot(
    data=customer_data,
    x="Total_Sales",
    hue="Gender",
    kde=True,
    bins=30
)

plt.title("Distribution of Customer Spending by Gender")
plt.xlabel("Total Spending (Rs.)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(
    "outputs/charts/sales_distribution_histogram.png",
    dpi=300
)
plt.close()

print("All customer-level statistical visualizations generated successfully!")
print("Total customers analyzed:", len(customer_data))
print("Charts saved in outputs/charts/")