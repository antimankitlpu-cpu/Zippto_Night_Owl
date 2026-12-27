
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

# Average GMV for night and day orders
night_avg = df[df["is_night"] == True]["gmv"].mean()
day_avg = df[df["is_night"] == False]["gmv"].mean()

print("\n========== QUESTION 4 ==========")
print("Average GMV of Night Orders: ₹", round(night_avg, 2))
print("Average GMV of Day Orders: ₹", round(day_avg, 2))

print("\n========== ANSWER COMPLETED ==========")
