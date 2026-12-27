
import pandas as pd

# Load original raw orders data
df = pd.read_csv("data/orders.csv")

# Count timestamps stamped in UTC (ending with Z)
utc_count = (
    df["created_at"]
    .astype(str)
    .str.endswith("Z")
    .sum()
)

print("QUESTION 11: RAW UTC TIMESTAMPS")
print("--------------------------------")
print("Total raw order rows:", len(df))
print("Rows with UTC timestamps:", utc_count)
