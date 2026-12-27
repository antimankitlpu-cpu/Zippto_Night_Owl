
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

# Load cleaned data
df = pd.read_csv(DATA_DIR / "orders_cleaned.csv")

# Convert data types
df["created_at"] = pd.to_datetime(df["created_at"])

numeric_columns = [
    "gmv",
    "discount",
    "delivery_fee",
    "promised_minutes",
    "delivered_minutes"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Identify night orders: 00:00 to before 04:00 IST
df["hour"] = df["created_at"].dt.hour
df["is_night"] = df["hour"] < 4

# Identify orders since night delivery launch
launch_date = pd.Timestamp("2026-09-28 00:00:00")
df["since_launch"] = df["created_at"] >= launch_date

# Save analysis-ready data
output_path = DATA_DIR / "orders_analysis_ready.csv"
df.to_csv(output_path, index=False)

print("\n========== ANALYSIS PREPARATION ==========")
print("Total rows:", len(df))
print("Night orders:", df["is_night"].sum())
print("Day orders:", (~df["is_night"]).sum())
print("Orders since launch:", df["since_launch"].sum())

print("\nNight/day distribution since launch:")
print(df[df["since_launch"]]["is_night"].value_counts())

print("\nTimestamp data type:", df["created_at"].dtype)
print("Saved file:", output_path)

print("\n========== PREPARATION COMPLETED ==========")
