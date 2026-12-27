
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

df = pd.read_csv(DATA_DIR / "orders_analysis_ready.csv")

# Count only delivered orders
delivered = df[df["status"] == "DELIVERED"]

print("\n========== QUESTION 1 ==========")
print("Total cleaned rows:", len(df))
print("Total delivered orders:", len(delivered))
print("Total refunded rows:", (df["status"] == "REFUNDED").sum())
print("Total cancelled rows:", (df["status"] == "CANCELLED").sum())

print("\n========== ANSWER COMPLETED ==========")
