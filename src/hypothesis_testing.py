import pandas as pd
import numpy as np
from scipy import stats

# Load dataset
df = pd.read_excel(
    "data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx"
)

# Keep required columns
df = df[["Customer_ID", "Gender", "Total_Sales"]].copy()

# Remove missing values
df = df.dropna()

# Aggregate total sales for each customer
customer_data = df.groupby("Customer_ID").agg(
    Gender=("Gender", "nunique"),
    Total_Sales=("Total_Sales", "sum")
).reset_index()

# Get each customer's gender
gender_mapping = df.groupby("Customer_ID")["Gender"].first()

customer_data["Gender"] = customer_data["Customer_ID"].map(
    gender_mapping
)

# Exclude customers with inconsistent gender records
valid_customers = df.groupby("Customer_ID")["Gender"].nunique()
valid_ids = valid_customers[valid_customers == 1].index

customer_data = customer_data[
    customer_data["Customer_ID"].isin(valid_ids)
]

# Separate customer spending by gender
male = customer_data.loc[
    customer_data["Gender"] == "Male", "Total_Sales"
]

female = customer_data.loc[
    customer_data["Gender"] == "Female", "Total_Sales"
]

# Descriptive statistics
male_mean = male.mean()
female_mean = female.mean()

male_std = male.std()
female_std = female.std()

# Welch's independent samples t-test
t_stat, p_value = stats.ttest_ind(
    male, female, equal_var=False
)

# Welch-Satterthwaite degrees of freedom
n1, n2 = len(male), len(female)

se1 = male_std**2 / n1
se2 = female_std**2 / n2

degrees_freedom = (se1 + se2)**2 / (
    (se1**2 / (n1 - 1)) +
    (se2**2 / (n2 - 1))
)

# Mean difference and 95% confidence interval
mean_difference = male_mean - female_mean
standard_error = np.sqrt(se1 + se2)

critical_value = stats.t.ppf(
    0.975, degrees_freedom
)

ci_lower = mean_difference - critical_value * standard_error
ci_upper = mean_difference + critical_value * standard_error

alpha = 0.05

decision = (
    "Reject Null Hypothesis"
    if p_value < alpha
    else "Fail to Reject Null Hypothesis"
)

# Display results
print("\nCUSTOMER-LEVEL HYPOTHESIS TEST")
print("-" * 45)

print(f"Male Customers: {n1}")
print(f"Female Customers: {n2}")

print(f"\nMale Average Spending: Rs. {male_mean:,.2f}")
print(f"Female Average Spending: Rs. {female_mean:,.2f}")

print(f"\nMean Difference: Rs. {mean_difference:,.2f}")
print(f"T-Statistic: {t_stat:.4f}")
print(f"P-Value: {p_value:.6f}")

print(f"95% CI: Rs. {ci_lower:,.2f} to Rs. {ci_upper:,.2f}")

print(f"\nDecision: {decision}")

if p_value < alpha:
    print("Conclusion: A statistically significant difference exists.")
else:
    print("Conclusion: No statistically significant difference was found.")

# Save results
results = pd.DataFrame({
    "Metric": [
        "Male Customers",
        "Female Customers",
        "Male Average Spending",
        "Female Average Spending",
        "Mean Difference",
        "T-Statistic",
        "P-Value",
        "Significance Level",
        "95% CI Lower Bound",
        "95% CI Upper Bound",
        "Decision"
    ],
    "Result": [
        n1,
        n2,
        male_mean,
        female_mean,
        mean_difference,
        t_stat,
        p_value,
        alpha,
        ci_lower,
        ci_upper,
        decision
    ]
})

results.to_csv(
    "outputs/hypothesis_testing_results.csv",
    index=False
)

print("\nUpdated results saved successfully!")