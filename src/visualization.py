import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/expenses.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')

# Category chart
category = df.groupby('Category')['Amount'].sum()

category.plot(kind='bar')
plt.title("Category-wise Spending")
plt.savefig('outputs/charts/category.png')
plt.close()

# Monthly chart
monthly = df.groupby('Month')['Amount'].sum()

monthly.plot()
plt.title("Monthly Spending Trend")
plt.savefig('outputs/charts/monthly.png')
plt.close()

print("Charts saved in outputs/charts/")