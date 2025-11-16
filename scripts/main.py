import pandas as pd 

df = pd.read_csv("/usercode/data/sales_data.csv")
print(df.head())

df["date"] = pd.to_datetime(df["date"])

print("Accuracy Check")
negative_prices = (df["price"] < 0).sum()
print(f"Negative Prices: {negative_prices}")
current_date = pd.Timestamp.now()
future_date_count = (df["date"] > current_date).sum()
print(f"Number of Future Dates: {future_date_count}\n")

print("Consistency Check\n")
unique_products = df["product"].unique()
unique_count = df["product"].nunique()
print(f"Unique products: {unique_products}")
print(f"Count of unique products: {unique_count}")
print("Completeness Check\n")
missing_values = df.isnull().sum()
completeness = df.notnull().mean().mean() * 100
print(missing_values)
print(f"Overall completeness rate: {completeness:.1f}%")
assert (df["price"] >= 0).all(), "Found negative prices"
/usercode/scripts/main.py