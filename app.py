import pandas as pd

# Load dataset
df = pd.read_csv("customer_data.csv")

print("Customer Churn Dataset\n")
print(df)

# Total Customers
total_customers = len(df)

# Churn Count
churn_count = df[df["Churn"] == "Yes"].shape[0]

# Churn Rate
churn_rate = (churn_count / total_customers) * 100

# Average Monthly Charges
avg_charges = df["MonthlyCharges"].mean()

# Average Tenure
avg_tenure = df["Tenure"].mean()

# Customers with High Support Calls
high_support = df[df["SupportCalls"] > 3]

# Generate Report
report = f"""
Customer Churn Analysis Report
------------------------------
Total Customers : {total_customers}

Customers Churned : {churn_count}

Churn Rate : {churn_rate:.2f}%

Average Monthly Charges : {avg_charges:.2f}

Average Tenure : {avg_tenure:.2f} months

Customers with High Support Calls:
{high_support}
"""

print(report)

# Save Report
with open("churn_report.txt", "w") as file:
    file.write(report)

print("Report saved as churn_report.txt")
