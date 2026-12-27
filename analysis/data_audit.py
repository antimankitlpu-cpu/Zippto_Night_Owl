
import pandas as pd
from pathlib import Path

# Project data folder path
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

# Read dataset
orders = pd.read_csv(DATA_DIR / "orders.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")
stores = pd.read_csv(DATA_DIR / "stores.csv")
riders = pd.read_csv(DATA_DIR / "riders.csv")
experiment = pd.read_csv(DATA_DIR / "experiment_assignment.csv")
rider_cost = pd.read_csv(DATA_DIR / "cost_rider_by_hour.csv")

print("\n========== ZIPPTO DATA AUDIT ==========")

# 1. Dataset row and column count
datasets = {
    "Orders": orders,
    "Customers": customers,
    "Stores": stores,
    "Riders": riders,
    "Experiment Assignment": experiment,
    "Rider Cost": rider_cost
}

for name, df in datasets.items():
    print(f"\n{name}")
    print("Total Rows:", len(df))
    print("Total Columns:", len(df.columns))
    print("Columns:", list(df.columns))

# 2. Missing values
print("\n========== MISSING VALUES ==========")
print(orders.isnull().sum())

# 3. Exact duplicate rows
print("\n========== DUPLICATE ROWS ==========")
print("Exact duplicate rows:", orders.duplicated().sum())

# 4. Order status
print("\n========== ORDER STATUS ==========")
print(orders["status"].value_counts(dropna=False))

# 5. Source system
print("\n========== SOURCE SYSTEM ==========")
print(orders["source_system"].value_counts(dropna=False))

# 6. Sample records
print("\n========== FIRST 5 ORDERS ==========")
print(orders.head())

print("\n========== AUDIT COMPLETED ==========")
