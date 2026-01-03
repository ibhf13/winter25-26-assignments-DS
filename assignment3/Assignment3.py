import os
import pandas as pd
from pathlib import Path

# Path of the script's folder
parent_folder = Path(__file__).resolve().parent

# Define the file path
file_path = os.path.join(parent_folder, "global_sales.csv")


def getDataFrame(file_path):
    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    else:
        print(f"File not found: {file_path}")
        return None


def format():
    return "\n\n ------------------------------------- \n\n"


# Part 1:
df = getDataFrame(file_path)
print(format())
print(df.head(), format())
print("Data types:\n\n", df.dtypes, format())


# Part 2:
# 1. Handling Missing Values and Casting:
units_sold_mean = df.Units_Sold.mean()
df.Units_Sold = df.Units_Sold.fillna(units_sold_mean)

# - Data Type Casting:
df["Sales"].astype(float)
df["Sales"] = df["Sales"].fillna(0)

# - Casting Dates:
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
print(df.dtypes, format())


# 2. Indexing and Setting:
df = df.set_index("OrderID")
df = df.reset_index()
df = df.set_index("Date")


# Part 3:
# 1. Filtering Data:
filter_greater_than = df["Sales"].apply(lambda x: x > 500)
filter_only_europe = df["Region"] == "Europe"
high_value_sales = df.loc[filter_greater_than & filter_only_europe]
print("high_value_sales:\n\n", high_value_sales.head(), format())


# 2. Updating and Adding Columns:
temp_df = getDataFrame(file_path)
temp_df.loc[4, "Units_Sold"] = 99
df["Profit"] = df["Sales"] * 0.20


# 3. Sorting Data:
sorted_df = df.sort_values(by=["Region", "Sales"], ascending=[True, False])
print("Sorted data:\n\n", sorted_df.head(), format())


# Part 4:
# 1. Regional Performance:
aggregated_data = df.groupby(["Region"]).agg(
    Total_sales=("Sales", "sum"), Avg_units_sold=("Units_Sold", "mean")
)
print(
    "The total sum of Sales and the average Units_Sold for each region:\n\n",
    aggregated_data,
    format(),
)

# 2. Product Deep Dive:
max_profit = df.groupby("Product")["Profit"].max()
print("The maximum Profit achieved for each product:\n\n", max_profit, format())


# 3. Time Series Analysis (Bonus/Challenge):
monthly_sales = df["Sales"].resample("ME").sum()
print("The monthly total sales:\n\n", monthly_sales)
