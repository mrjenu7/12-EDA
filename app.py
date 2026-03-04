import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("sales_data.csv")

# Create revenue column
df["revenue"] = df["price"] * df["quantity"]

# Total revenue
total_revenue = df["revenue"].sum()
print("Total Revenue:", total_revenue)

# Revenue by product
product_revenue = df.groupby("product")["revenue"].sum()
print("\nRevenue by Product:")
print(product_revenue)

# Plot revenue
product_revenue.plot(kind="bar")
plt.title("Revenue by Product")
plt.ylabel("Revenue")
plt.show()