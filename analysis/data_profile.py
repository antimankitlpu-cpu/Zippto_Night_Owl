
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
orders = pd.read_csv(BASE_DIR / "data" / "orders.csv")

print("\n========== CITY NAMES ==========")
print(orders["city"].value_counts(dropna=False))

print("\n========== TEST ORDERS ==========")
print(orders["is_test"].value_counts(dropna=False))

print("\n========== ORDER STATUS ==========")
print(orders["status"].value_counts(dropna=False))

print("\n========== REFUND RECORDS ==========")
refunds = orders[orders["status"] == "REFUNDED"]
print("Total refund rows:", len(refunds))
print(refunds.head(10).to_string(index=False))

print("\n========== DUPLICATE ORDER IDs ==========")
print("Duplicate order IDs:", orders["order_id"].duplicated().sum())

print("\n========== TIMESTAMP SAMPLES ==========")
print(orders["created_at"].head(20).to_string(index=False))

print("\n========== TIMESTAMP FORMAT COUNTS ==========")
timestamps = orders["created_at"].astype(str)
print("UTC Z timestamps:", timestamps.str.endswith("Z").sum())
print("Explicit timezone offsets:", timestamps.str.contains(r"[+-]\d{2}:\d{2}$").sum())
print("Total timestamp rows:", len(timestamps))

print("\n========== DATA PROFILE COMPLETED ==========")
