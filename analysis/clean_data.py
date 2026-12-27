
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

# Load raw data
orders = pd.read_csv(DATA_DIR / "orders.csv")

print("Original rows:", len(orders))

# 1. Standardize city names
city_mapping = {
    "bombay": "Mumbai",
    "mumbai": "Mumbai",
    "bangalore": "Bengaluru",
    "blr": "Bengaluru",
    "bengaluru": "Bengaluru",
    "gurgaon": "Gurugram",
    "gurugram": "Gurugram",
    "hyd": "Hyderabad",
    "hyderabad": "Hyderabad"
}

orders["city"] = (
    orders["city"]
    .str.strip()
    .str.lower()
    .map(city_mapping)
)

# 2. Convert timestamps to IST
def convert_to_ist(value):
    value = str(value)

    if value.endswith("Z"):
        return (
            pd.to_datetime(value, utc=True)
            .tz_convert("Asia/Kolkata")
            .tz_localize(None)
        )
    else:
        return pd.to_datetime(value)

orders["created_at"] = orders["created_at"].apply(convert_to_ist)

# 3. Remove exact duplicate rows
before_exact = len(orders)
orders = orders.drop_duplicates()
exact_removed = before_exact - len(orders)

# 4. Remove duplicate order IDs
before_id = len(orders)
orders = orders.drop_duplicates(subset="order_id", keep="first")
id_removed = before_id - len(orders)

# 5. Remove test orders
before_test = len(orders)
orders = orders[orders["is_test"] == False].copy()
test_removed = before_test - len(orders)

# Save cleaned data
output_path = DATA_DIR / "orders_cleaned.csv"
orders.to_csv(output_path, index=False)

print("\n========== CLEANING SUMMARY ==========")
print("Original rows:", 340249)
print("Exact duplicate rows removed:", exact_removed)
print("Duplicate order IDs removed:", id_removed)
print("Test orders removed:", test_removed)
print("Final rows:", len(orders))
print("Saved file:", output_path)
print("\nCity names after cleaning:")
print(orders["city"].value_counts())
