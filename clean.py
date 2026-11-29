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
