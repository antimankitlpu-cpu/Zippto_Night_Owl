
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

df = pd.read_csv(DATA_DIR / "orders_cleaned.csv")

print("\n========== CLEANED DATA VERIFICATION ==========")

print("Total rows:", len(df))
print("Duplicate order IDs:", df["order_id"].duplicated().sum())
print("Exact duplicate rows:", df.duplicated().sum())
print("Test orders remaining:", df["is_test"].sum())

print("\nCity names:")
print(df["city"].value_counts())

print("\nTimestamp sample:")
print(df["created_at"].head(5))

print("\nMinimum timestamp:", df["created_at"].min())
print("Maximum timestamp:", df["created_at"].max())

print("\n========== VERIFICATION COMPLETED ==========")
