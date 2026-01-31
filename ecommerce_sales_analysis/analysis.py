import pandas as pd

# Load Dataset
df = pd.read_csv("data/sales_data.csv")

# Clean Data
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Price"] * df["Quantity"]

# Basic Info
print("\n--- Dataset Overview ---")
print(df.head())

# Total Sales
total_revenue = df["Revenue"].sum()
print("\n💰 Total Revenue: ₹", total_revenue)

# Best Selling Products
top_products = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

print("\n🔥 Top Selling Products:")
print(top_products)

# Monthly Sales
df["Month"] = df["Date"].dt.month
monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\n📅 Monthly Revenue:")
print(monthly_sales)

# Best City
top_city = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)

print("\n🌍 Best Performing Cities:")
print(top_city)
