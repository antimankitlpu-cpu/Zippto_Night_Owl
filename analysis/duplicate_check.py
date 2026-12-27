
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
orders = pd.read_csv(BASE_DIR / "data" / "orders.csv")

# Find repeated order IDs
duplicate_rows = orders[
    orders.duplicated(subset=["order_id"], keep=False)
].sort_values("order_id")

print("\n========== DUPLICATE ORDER ID ANALYSIS ==========")

print("Rows having repeated order IDs:", len(duplicate_rows))
print("Number of repeated order IDs:",
      duplicate_rows["order_id"].nunique())

print("\n========== DUPLICATE FREQUENCY ==========")
frequency = duplicate_rows["order_id"].value_counts()
print(frequency.value_counts().sort_index())

print("\n========== FIRST 20 DUPLICATE GROUPS ==========")
print(duplicate_rows.head(40).to_string(index=False))

print("\n========== STATUS OF DUPLICATE ROWS ==========")
print(duplicate_rows["status"].value_counts())

print("\n========== SOURCE SYSTEM OF DUPLICATES ==========")
print(duplicate_rows["source_system"].value_counts())

print("\n========== DUPLICATE ROW CHECK COMPLETED ==========")






print("\n========== DUPLICATE DATA CONSISTENCY ==========")

check_columns = [
    "customer_id",
    "store_id",
    "rider_id",
    "status",
    "gmv",
    "discount",
    "delivery_fee",
    "promised_minutes",
    "delivered_minutes",
    "is_test"
]

for col in check_columns:
    differences = (
        duplicate_rows.groupby("order_id")[col]
        .nunique(dropna=False)
    )
    print(f"{col}: {int((differences > 1).sum())} IDs have differences")

print("\n========== CONSISTENCY CHECK COMPLETED ==========")

