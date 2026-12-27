
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

df = pd.read_csv(DATA_DIR / "orders_analysis_ready.csv")

# Filter orders since launch
df = df[df["since_launch"] == True].copy()

# Calculate net GMV city-wise
city_gmv = (
    df.groupby("city")["gmv"]
    .sum()
    .reset_index()
    .rename(columns={"gmv": "net_gmv"})
    .sort_values("net_gmv", ascending=False)
)

print("\n========== QUESTION 2 ==========")
print("City-wise Net GMV since launch:")
print(city_gmv.to_string(index=False))

print("\n========== ANSWER COMPLETED ==========")
