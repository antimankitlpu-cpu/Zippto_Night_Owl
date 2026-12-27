
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

df = pd.read_csv(DATA_DIR / "orders_analysis_ready.csv")

# Delivered orders since launch
df = df[
    (df["status"] == "DELIVERED") &
    (df["since_launch"] == True)
].copy()

# On-time delivery condition
df["on_time"] = (
    df["delivered_minutes"] <= df["promised_minutes"]
)

# Calculate night and day on-time percentage
night = df[df["is_night"] == True]
day = df[df["is_night"] == False]

night_on_time = night["on_time"].mean() * 100
day_on_time = day["on_time"].mean() * 100

print("\n========== QUESTION 5 ==========")
print("Night delivered orders:", len(night))
print("Night on-time delivery:", round(night_on_time, 2), "%")

print("\nDay delivered orders:", len(day))
print("Day on-time delivery:", round(day_on_time, 2), "%")

print("\n========== ANSWER COMPLETED ==========")
