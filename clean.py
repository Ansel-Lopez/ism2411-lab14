# Self-Assessment
#
# 1. I think deciding whether to drop data is the hardest
#    because removing rows could mean losing important sales.
#    I would want to know why the data is missing first.
#
# 2. I added comments explaining why I removed rows
#    with missing order information, filled missing quantities,
#    and kept negative revenue for refunds.
#
# 3. The most surprising thing was seeing a quantity
#    of 9999. This seems like a data entry mistake
#    instead of a real customer order.

import pandas as pd

# --- Exercise 1 ---

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Data Quality Issues
#
# 1. Customer ID has 362 missing values which is
# around 7.5% of the data, thats a lot of missing IDs.
#
# 2. Quantity Sold has 94 missing values, meaning
# some orders dont have the amount sold listed.
#
# 3. Unit Price is showing as str instead of a number,
# so we would need to change it to float.
#
# 4. Order ID is missing 31 values and Order Date
# is missing 25, this could cause problems later.

# --- Exercise 2 ---

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

# --- Exercise 3 ---

print(df.shape)

# Remove rows missing Order ID or Order Date
# because these are needed to identify orders.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing quantities with the average
# so we can keep these orders in the data.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Keep missing Customer IDs because the sales
# still happened.

print(df.shape)
print(df.isnull().sum())

# --- Exercise 4 ---

# Change order_date into datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print(df["order_date"].isnull().sum())

# Remove dollar signs and commas from unit_price
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)

# Change unit_price into float
df["unit_price"] = df["unit_price"].astype(float)

# Change quantity_sold into integers
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# --- Exercise 5 ---

print(df.duplicated().sum())

df = df.drop_duplicates()

print(df.shape)

# --- Exercise 6 ---

print(df.describe())

# Check for the quantity of 9999.
# This is not a real order, so remove these rows.
df = df[df["quantity_sold"] != 9999]

# Keep negative revenue because it can mean
# an item was returned or refunded.

print(df.shape)

# --- Exercise 7 ---

df.to_csv("data/clean_sales.csv", index=False)

# Reload the saved file
clean_df = pd.read_csv("data/clean_sales.csv")

print(clean_df.info())

# Reload again with the date column recognized
clean_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(clean_df.dtypes)
