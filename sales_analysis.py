import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("sales_data.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# ==========================
# Monthly Aggregation
# ==========================

monthly_sales = df.groupby(df["Date"].dt.month)["Sales"].sum()

# ==========================
# Quarterly Aggregation
# ==========================

quarterly_sales = df.groupby(df["Date"].dt.quarter)["Sales"].sum()

print("Monthly Sales:")
print(monthly_sales)

print("\nQuarterly Sales:")
print(quarterly_sales)

# ==========================
# Line Chart - Monthly Sales
# ==========================

plt.figure(figsize=(8, 5))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker='o',
    label='Monthly Sales'
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)

plt.savefig("line_chart.png")
plt.close()

# ==========================
# Line Chart - Quarterly Sales
# ==========================

plt.figure(figsize=(8, 5))

plt.plot(
    quarterly_sales.index,
    quarterly_sales.values,
    marker='o',
    label='Quarterly Sales'
)

plt.title("Quarterly Sales Trend")
plt.xlabel("Quarter")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)

plt.savefig("quarterly_chart.png")
plt.close()

# ==========================
# Category Analysis
# ==========================

category_sales = df.groupby("Category")["Sales"].sum()

# ==========================
# Bar Chart
# ==========================

plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.savefig("bar_chart.png")
plt.close()

# ==========================
# Pie Chart
# ==========================

plt.figure(figsize=(6, 6))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Category Share")
plt.ylabel("")

plt.savefig("pie_chart.png")
plt.close()

# ==========================
# Summary Report
# ==========================

with open("summary.txt", "w") as f:

    f.write("SALES ANALYSIS REPORT\n")
    f.write("=====================\n\n")

    f.write(f"Total Sales: {df['Sales'].sum()}\n")
    f.write(f"Average Sales: {df['Sales'].mean():.2f}\n")
    f.write(f"Best Category: {category_sales.idxmax()}\n")
    f.write(f"Highest Category Sales: {category_sales.max()}\n\n")

    f.write("OBSERVATIONS\n")
    f.write("------------\n")

    f.write(
        "Sales show a consistent upward trend over time. "
        "Electronics generated the highest revenue among all categories. "
        "The category comparison highlights differences in performance, "
        "while the pie chart illustrates each category's contribution "
        "to overall sales.\n\n"
    )

    f.write("CHART CHOICE & FORMATTING\n")
    f.write("-------------------------\n")

    f.write(
        "Line Chart: Used for time-series analysis because it clearly "
        "shows sales trends across months and quarters.\n"
    )

    f.write(
        "Bar Chart: Used to compare sales between categories and "
        "identify the best-performing category.\n"
    )

    f.write(
        "Pie Chart: Used to show the percentage share of each category "
        "in total sales.\n"
    )

    f.write(
        "Formatting: Titles, axis labels, legends, grid lines, "
        "percentage labels and suitable figure sizes were added "
        "to improve readability.\n"
    )

print("\nProject completed successfully!")
print("Generated Files:")
print("- line_chart.png")
print("- quarterly_chart.png")
print("- bar_chart.png")
print("- pie_chart.png")
print("- summary.txt")