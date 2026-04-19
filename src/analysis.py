import pandas as pd

# Load data
df = pd.read_csv('data/expenses.csv')

# Convert date
df['Date'] = pd.to_datetime(df['Date'])

# Add Month column
df['Month'] = df['Date'].dt.to_period('M')

# Total spending
total_spending = df['Amount'].sum()

# Category-wise spending
category_spending = df.groupby('Category')['Amount'].sum()

# Monthly spending
monthly_spending = df.groupby('Month')['Amount'].sum()

print("Total Spending:", total_spending)
print("\nCategory-wise Spending:\n", category_spending)
print("\nMonthly Spending:\n", monthly_spending)