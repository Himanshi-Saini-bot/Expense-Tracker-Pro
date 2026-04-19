import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Expense Tracker Pro", layout="centered")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>

/* Layout */
.block-container {
    max-width: 1000px;
    padding-top: 2rem;
}

/* Background */
[data-testid="stAppViewContainer"] {
    background-color: #f9fafb;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #ffffff;
}

/* KPI Cards */
.metric-card {
    padding: 18px;
    border-radius: 12px;
    text-align: center;
    color: white;
    box-shadow: 0 4px 10px rgba(0,0,0,0.15);
}

/* Card Colors */
.card-blue {
    background: linear-gradient(135deg, #2563eb, #1e40af);
}

.card-green {
    background: linear-gradient(135deg, #10b981, #047857);
}

.card-red {
    background: linear-gradient(135deg, #ef4444, #b91c1c);
}

.metric-card h3 {
    font-size: 14px;
    opacity: 0.9;
}

.metric-card h2 {
    font-size: 26px;
    font-weight: bold;
}

/* Titles */
h1 { font-size: 28px; }
h2 { font-size: 22px; }
h3 { font-size: 18px; }

/* Buttons */
.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    padding: 6px 12px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- LOAD DATA --------------------
file_path = 'data/expenses.csv'

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    df = pd.DataFrame(columns=['Date','Category','Amount','Payment_Method'])

# Fix datetime
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df.dropna(subset=['Date'], inplace=True)

df['Month'] = df['Date'].dt.to_period('M')

# -------------------- TITLE --------------------
st.title("💰 Expense Tracker Dashboard")

# -------------------- SIDEBAR --------------------
st.sidebar.header("🔍 Filters")

start_date = st.sidebar.date_input("Start Date", df['Date'].min())
end_date = st.sidebar.date_input("End Date", df['Date'].max())

category_filter = st.sidebar.multiselect(
    "Category",
    df['Category'].unique(),
    default=df['Category'].unique()
)

payment_filter = st.sidebar.multiselect(
    "Payment Method",
    df['Payment_Method'].unique(),
    default=df['Payment_Method'].unique()
)

# -------------------- ADD EXPENSE --------------------
st.sidebar.header("➕ Add Expense")

with st.sidebar.form("expense_form"):
    new_date = st.date_input("Date")
    new_category = st.selectbox("Category", ['Food','Travel','Rent','Shopping','Entertainment','Bills','Health'])
    new_amount = st.number_input("Amount", min_value=1)
    new_payment = st.selectbox("Payment", ['Cash','Card','UPI'])

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        new_row = pd.DataFrame([[new_date, new_category, new_amount, new_payment]],
                               columns=['Date','Category','Amount','Payment_Method'])
        
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(file_path, index=False)

        st.success("✅ Expense Added!")

# -------------------- FIX DATE FILTER --------------------
start_date = pd.to_datetime(start_date).normalize()
end_date = pd.to_datetime(end_date).normalize()

# -------------------- FILTER DATA --------------------
filtered_df = df[
    (df['Date'] >= start_date) &
    (df['Date'] <= end_date) &
    (df['Category'].isin(category_filter)) &
    (df['Payment_Method'].isin(payment_filter))
]

# -------------------- KPI --------------------
total = filtered_df['Amount'].sum()
avg = filtered_df['Amount'].mean()
max_val = filtered_df['Amount'].max()

col1, col2, col3 = st.columns(3)

col1.markdown(f"""
<div class='metric-card card-blue'>
    <h3>Total Spending</h3>
    <h2>₹{total:,}</h2>
</div>
""", unsafe_allow_html=True)

col2.markdown(f"""
<div class='metric-card card-green'>
    <h3>Average Spending</h3>
    <h2>₹{avg:.2f}</h2>
</div>
""", unsafe_allow_html=True)

col3.markdown(f"""
<div class='metric-card card-red'>
    <h3>Max Expense</h3>
    <h2>₹{max_val}</h2>
</div>
""", unsafe_allow_html=True)

st.write("")

# -------------------- COLORS --------------------
colors = ['#2563eb', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#14b8a6', '#f97316']

# -------------------- CATEGORY CHART --------------------
col4, col5 = st.columns(2)

category_data = filtered_df.groupby('Category')['Amount'].sum().sort_values()

with col4:
    st.subheader("📊 Category")
    fig, ax = plt.subplots(figsize=(5,4))
    category_data.plot(kind='barh', ax=ax, color=colors)
    ax.grid(axis='x', linestyle='--', alpha=0.3)
    st.pyplot(fig)

with col5:
    st.subheader("🥧 Distribution")
    fig2, ax2 = plt.subplots(figsize=(4,4))
    category_data.plot(
        kind='pie',
        autopct='%1.1f%%',
        colors=colors,
        startangle=90,
        wedgeprops={'edgecolor': 'white'}
    )
    ax2.set_ylabel('')
    st.pyplot(fig2)

# -------------------- MONTHLY TREND --------------------
st.subheader("📈 Monthly Trend")

monthly_data = filtered_df.groupby('Month')['Amount'].sum()

fig3, ax3 = plt.subplots(figsize=(6,3))
monthly_data.plot(marker='o', linewidth=2, color='#2563eb', ax=ax3)
ax3.grid(True, linestyle='--', alpha=0.3)
st.pyplot(fig3)

# -------------------- INSIGHTS --------------------
st.subheader("🧠 Insights")

if not category_data.empty:
    st.success(f"Top category: {category_data.idxmax()}")

if avg > 3000:
    st.warning("High spending detected!")
else:
    st.info("Spending is under control")

# -------------------- TABLE --------------------
st.subheader("📄 Transactions")
st.dataframe(filtered_df.tail(50))

# -------------------- DOWNLOAD --------------------
st.download_button(
    "⬇ Download Data",
    data=filtered_df.to_csv(index=False),
    file_name="expenses_filtered.csv"
)