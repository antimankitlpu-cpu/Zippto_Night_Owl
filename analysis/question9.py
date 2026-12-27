
import pandas as pd

# Load cleaned analysis data
df = pd.read_csv("data/orders_analysis_ready.csv")

# Delivered orders since launch
delivered = df[
    (df["status"] == "DELIVERED") &
    (df["since_launch"] == True)
].copy()

# Refund rows since launch
refunds = df[
    (df["status"] == "REFUNDED") &
    (df["since_launch"] == True)
].copy()

# Link refund rows to original order IDs
refunds["original_order_id"] = (
    refunds["order_id"].astype(str).str.replace(r"-R$", "", regex=True)
)

valid_order_ids = set(delivered["order_id"])
refunds = refunds[
    refunds["original_order_id"].isin(valid_order_ids)
].copy()

# Calculate night and day GMV and refunded GMV
for label, condition in [
    ("Night", delivered["is_night"] == True),
    ("Day", delivered["is_night"] == False)
]:
    order_ids = set(delivered.loc[condition, "order_id"])

    total_gmv = delivered.loc[condition, "gmv"].sum()

    matching_refunds = refunds[
        refunds["original_order_id"].isin(order_ids)
    ]

    refunded_gmv = abs(matching_refunds["gmv"].sum())

    refund_rate = (refunded_gmv / total_gmv) * 100

    print(f"\n{label} Orders")
    print("----------------")
    print("Total GMV: Rs.", round(total_gmv, 2))
    print("Refunded GMV: Rs.", round(refunded_gmv, 2))
    print("Refund Rate:", round(refund_rate, 2), "%")
