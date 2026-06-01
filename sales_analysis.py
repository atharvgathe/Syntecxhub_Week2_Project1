import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# Monthly Sales Aggregation
monthly_sales = df.groupby(df["Date"].dt.month)["Sales"].sum()

# Line Chart
plt.figure(figsize=(8,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.savefig("line_chart.png")
plt.close()

# Category Sales
category_sales = df.groupby("Category")["Sales"].sum()

# Bar Chart
plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.savefig("bar_chart.png")
plt.close()

# Pie Chart
plt.figure(figsize=(6,6))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Category Share")
plt.savefig("pie_chart.png")
plt.close()

# Summary File
with open("summary.txt", "w") as f:
    f.write("Sales Analysis Summary\n")
    f.write("---------------------\n")
    f.write(f"Total Sales: {df['Sales'].sum()}\n")
    f.write(f"Best Category: {category_sales.idxmax()}\n")
    f.write(f"Highest Sales: {category_sales.max()}\n")

print("Project completed successfully!")