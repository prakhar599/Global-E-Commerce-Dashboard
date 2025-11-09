import pandas as pd
import matplotlib.pyplot as plt

orders = pd.read_csv("superstore.csv")

# Handle missing values
orders = orders.dropna(subset=["Profit", "Sales"])

# Convert dates
orders["Order.Date"] = pd.to_datetime(orders["Order.Date"])
orders["Ship.Date"] = pd.to_datetime(orders["Ship.Date"])

# Calculate shipping duration
orders["Shipping.Days"] = (orders["Ship.Date"] - orders["Order.Date"]).dt.days

# Remove outliers
orders = orders[orders["Sales"] < orders["Sales"].quantile(0.99)]

# Save cleaned data
orders.to_csv("cleaned_orders.csv", index=False)

print(orders.describe())

# Total sales and profit by region
region_summary = orders.groupby("Region")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
print(region_summary)

# Monthly trend
monthly = orders.groupby(orders["Order.Date"].dt.to_period("M"))["Sales"].sum()
monthly.plot(title="Monthly Sales Trend")

plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()
