import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Number of records (LARGE DATASET)
NUM_RECORDS = 50000   # You can increase to 100000+

categories = ['Food', 'Travel', 'Rent', 'Shopping', 'Entertainment', 'Bills', 'Health']
payment_methods = ['Cash', 'Card', 'UPI']

# Generate random dates (last 1 year)
start_date = datetime.now() - timedelta(days=365)

data = []

for i in range(NUM_RECORDS):
    date = start_date + timedelta(days=random.randint(0, 365))
    
    category = random.choice(categories)
    payment = random.choice(payment_methods)
    
    # Amount logic (realistic)
    if category == 'Rent':
        amount = random.randint(5000, 20000)
    elif category == 'Travel':
        amount = random.randint(100, 3000)
    else:
        amount = random.randint(50, 2000)
    
    data.append([date.strftime('%Y-%m-%d'), category, amount, payment])

df = pd.DataFrame(data, columns=['Date', 'Category', 'Amount', 'Payment_Method'])

# Save dataset
df.to_csv('data/expenses.csv', index=False)

print("Dataset Created Successfully!")
print(df.head())