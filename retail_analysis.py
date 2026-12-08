import pandas as pd
import matplotlib.pyplot as plt

sales_data = pd.read_csv("data/sales_data.csv")
print(sales_data.head())

sales_data["Revenue"]= sales_data["Quantity"] *sales_data["Unit_Price"]
total_revenue = sales_data["Revenue"].sum()
print(f"Total Revenue: R{total_revenue}")

product_sales = sales_data.groupby("Product")["Revenue"].sum()
product_revenue = product_sales.sort_values(ascending=False)
print("\nRevenue by Product:")
print (product_revenue)

print("\nDataset Information:")
print(sales_data.info())
print("\nMissing Values:")
print(sales_data.isnull().sum())
print("\nDuplicate Records:")
print(sales_data.duplicated().sum())

print(sales_data.isnull().sum())
sales = sales_data.dropna()
print("\nMissing values after cleaning:")
print(sales.isnull().sum())

sales = sales.drop_duplicates()
print("\nDuplicate records after cleaning:")
print(sales.duplicated().sum())

sales["Date"] = pd.to_datetime(sales["Date"])
print("\nUpdated Data Types:")
print(sales.dtypes)

print("Invalid quantities:")
print(sales[sales["Quantity"] <= 0])
print("Invalid prices:")
print(sales[sales["Unit_Price"] <= 0])

sales.to_csv("data/cleaned_sales_data.csv", index=False)
print("\nCleaned dataset saved successfully!")

print("\nDataset shape:")
print(sales.shape)
print("\nStatistical Summary:")
print(sales.describe())
print("\nDataset columns:")
print(sales.columns)

total_revenue = sales["Revenue"].sum()
print(f"\nTotal Revenue: R{total_revenue}")
average_revenue = sales["Revenue"].mean()
print(f"Average Revenue : R{round(average_revenue, 2)}")
total_quantity = sales["Quantity"].sum()
print(f"Total products Sold: {total_quantity}")

best_selling_products = sales.groupby("Product")["Quantity"].sum()
best_selling_products = best_selling_products.sort_values(
    ascending=False
)
print("\nBest-Selling Products:")
print(best_selling_products)

category_revenue = sales.groupby("Category")["Revenue"].sum()
category_revenue = category_revenue.sort_values(
    ascending=False
)
print("\nRevenue by Category:")
print(category_revenue)

sales["Month"] = sales["Date"].dt.month_name()
monthly_revenue = sales.groupby("Month")["Revenue"].sum()
print("\nMonthly Revenue:")
print(monthly_revenue)

sales = pd.read_csv("data/cleaned_sales_data.csv")
sales["Date"] = pd.to_datetime(sales["Date"])
sales["Revenue"] = sales["Quantity"] * sales["Unit_Price"]

monthly_revenue = sales.groupby(
    sales["Date"].dt.month_name()
)["Revenue"].sum()
month_order = [
    "January", "February", "March",
    "April", "May", "June", "July",
    "August", "September", "October",
    "November", "December"
]
monthly_revenue = monthly_revenue.reindex(
    [m for m in month_order if m in monthly_revenue.index]
)
plt.figure(figsize=(10, 5))
monthly_revenue.plot(kind="bar")
plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (R)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualisations/monthly_sales.png")
plt.show()

product_quantity = sales.groupby(
    "Product"
)["Quantity"].sum().sort_values()
plt.figure(figsize=(9, 5))
product_quantity.plot(kind="barh")
plt.title("Best-Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("visualisations/product_sales.png")
plt.show()

category_revenue = sales.groupby(
    "Category"
)["Revenue"].sum()
plt.figure(figsize=(7, 7))
plt.pie(
    category_revenue,
    labels=category_revenue.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Revenue by Product Category")
plt.savefig("visualisations/category_revenue.png")
plt.show()

daily_revenue = sales.groupby(
    "Date"
)["Revenue"].sum()
plt.figure(figsize=(11, 5))
daily_revenue.plot(kind="line", marker="o")
plt.title("Daily Retail Sales Trend")
plt.xlabel("Date")
plt.ylabel("Revenue (R)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("visualisations/daily_sales_trend.png")
plt.show()

# Business insights

total_revenue = sales["Revenue"].sum()
best_product = sales.groupby(
    "Product"
)["Quantity"].sum().idxmax()
highest_revenue_product = sales.groupby(
    "Product"
)["Revenue"].sum().idxmax()
monthly_revenue = sales.groupby(
    sales["Date"].dt.month_name()
)["Revenue"].sum()
best_month = monthly_revenue.idxmax()
category_revenue = sales.groupby(
    "Category"
)["Revenue"].sum()
best_category = category_revenue.idxmax()
print("\nRETAIL BUSINESS INSIGHTS ")
print("Total Revenue: R", total_revenue)
print("Best-Selling Product:", best_product)
print("Highest Revenue Product:", highest_revenue_product)
print("Best Performing Month:", best_month)
print("Highest Revenue Category:", best_category)
print("")
