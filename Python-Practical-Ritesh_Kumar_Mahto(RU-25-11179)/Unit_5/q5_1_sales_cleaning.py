# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation
import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

# ---------- 1. Build raw data (16 unique rows + 2 duplicates, with NaNs) ----------
data = {
    "Order_ID": list(range(1001, 1017)),
    "Date": pd.to_datetime(["2026-01-05", "2026-01-12", "2026-01-18", "2026-02-02", "2026-02-09",
                            "2026-02-15", "2026-03-03", "2026-03-10", "2026-03-21", "2026-04-04",
                            "2026-04-11", "2026-04-25", "2026-05-06", "2026-05-14", "2026-05-29",
                            "2026-06-07"]),
    "Region": ["North", "South", "East", "West", "North", "South", "East", np.nan,
               "North", "South", "East", "West", "North", "South", "East", "West"],
    "Category": ["Electronics", "Furniture", "Stationery", "Electronics", "Furniture", "Stationery",
                 "Electronics", "Furniture", "Stationery", np.nan, "Electronics", "Furniture",
                 "Stationery", "Electronics", "Furniture", "Stationery"],
    "Product": ["Laptop", "Chair", "Pen Box", "Phone", "Desk", "Notebook", "Tablet", "Shelf",
                "Marker", "Monitor", "Laptop", "Chair", "Pen Box", "Phone", "Desk", "Notebook"],
    "Units_Sold": [5, 12, 100, 8, np.nan, 150, 6, 9, 80, 7, 4, np.nan, 120, 10, 5, 200],
    "Unit_Price": [55000, 3500, 150, 22000, 9000, 60, 18000, np.nan, 45, 12000, 56000, 3600,
                   np.nan, 21000, 9500, 55],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)       # add 2 duplicate rows
print("RAW DATA SHAPE:", df.shape)
print("Missing values per column:\n", df.isna().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum())

# ---------- 2. Clean ----------
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])
print("After cleaning ->", df.shape, "| missing:", int(df.isna().sum().sum()), "\n")

# ---------- 3. Series arithmetic & data alignment ----------
units = pd.Series(df["Units_Sold"].values, index=df["Order_ID"])
price = pd.Series(df["Unit_Price"].values, index=df["Order_ID"])
discount = pd.Series({1001: 0.05, 1004: 0.10, 1007: 0.08})        # partial index -> alignment
total_series = units * price                                       # aligned on Order_ID
net = total_series * (1 - discount.reindex(total_series.index, fill_value=0))
df["Total_Sales"] = df["Order_ID"].map(total_series)
df["Net_Sales"] = df["Order_ID"].map(net)
print(df.head(), "\n")

# ---------- 4. loc / iloc ----------
print("loc  - Electronics rows with Total_Sales > 100000:")
print(df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 100000),
             ["Order_ID", "Product", "Total_Sales"]], "\n")
print("iloc - first 3 rows, columns 0-4:")
print(df.iloc[:3, :5], "\n")

# ---------- 5. Grouped summaries & describe ----------
print("Sales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Sales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Region x Category:")
print(df.groupby(["Region", "Category"]).agg(total=("Total_Sales", "sum"),
                                             avg_units=("Units_Sold", "mean"),
                                             orders=("Order_ID", "count")).round(2), "\n")
print("describe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"), index=False)
print("\nSaved: sales_cleaned.csv")
