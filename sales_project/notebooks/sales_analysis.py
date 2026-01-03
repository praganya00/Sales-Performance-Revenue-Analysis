import pandas as pd

df = pd.read_csv(
    "samplesuperstore.csv/Sample - Superstore.csv",
    encoding="latin1"
)

print(df.head())
print(df.info())
# Total Sales
total_sales = df["Sales"].sum()

# Total Profit
total_profit = df["Profit"].sum()

# Total Orders
total_orders = df["Order ID"].nunique()

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
region_summary = (
    df.groupby("Region")[["Sales", "Profit"]]
    .sum()
    .sort_values(by="Sales", ascending=False)
)

print(region_summary)
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales.head())
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)
loss_orders = df[df["Profit"] < 0]

print("Loss-making orders:", loss_orders.shape[0])
# Business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
region_performance = (
    df.groupby("Region")[["Sales", "Profit"]]
    .sum()
    .sort_values(by="Sales", ascending=False)
)

print(region_performance)
# Convert Order Date
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Create Month column
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales.head())
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)
loss_orders = df[df["Profit"] < 0]

print("Total loss-making orders:", loss_orders.shape[0])
loss_orders = df[df["Profit"] < 0]

print("Total loss-making orders:", loss_orders.shape[0])
import matplotlib.pyplot as plt

monthly_sales.plot(kind="line", title="Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()
region_performance["Sales"].plot(kind="bar", title="Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()
category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
)

category_profit.plot(kind="bar", title="Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.show()
plt.scatter(df["Discount"], df["Profit"])
plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.show()
