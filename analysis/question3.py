
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

df = pd.read_csv(DATA_DIR / "orders_analysis_ready.csv")

# Only delivered orders since launch
df = df[
    (df["status"] == "DELIVERED") &
    (df["since_launch"] == True)
].copy()

# Count night and day orders
night_orders = df[df["is_night"] == True].shape[0]
total_orders = len(df)

# Calculate night order percentage
night_percentage = (night_orders / total_orders) * 100

print("\n========== QUESTION 3 ==========")
print("Total delivered orders since launch:", total_orders)
print("Night orders (12 AM - 4 AM):", night_orders)
print("Night order percentage:", round(night_percentage, 2), "%")
print("\n========== ANSWER COMPLETED ==========")
