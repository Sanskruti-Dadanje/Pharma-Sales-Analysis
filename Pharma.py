import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1️⃣ Load dataset
df = pd.read_csv("Pharmaceutical_sales_data.csv", encoding="latin1")

# 2️⃣ Clean data
df = df.dropna(subset=["Product Name", "Sales", "Quantity", "Price", "Year"])
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# 3️⃣ Feature Engineering
df["Revenue"] = df["Quantity"] * df["Price"]
df["Profit Margin %"] = (df["Revenue"] - df["Sales"]) / df["Revenue"] * 100
df["Year_Month"] = df["Month"].astype(str) + "-" + df["Year"].astype(str)

# 4️⃣ Save single cleaned dataset for Power BI
df.to_csv("clean_pharma_sales.csv", index=False)

print("✅ Cleaned dataset saved as 'clean_pharma_sales.csv'")
