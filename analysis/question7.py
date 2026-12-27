
import pandas as pd
import json

# Load data
orders = pd.read_csv("data/orders_analysis_ready.csv")
stores = pd.read_csv("data/stores.csv")
rider_costs = pd.read_csv("data/cost_rider_by_hour.csv")

with open("data/cost_sheet.json", "r") as file:
    costs = json.load(file)

orders["created_at"] = pd.to_datetime(orders["created_at"])

# Filter delivered night orders since launch
launch_date = pd.Timestamp("2026-09-28 00:00:00")

night = orders[
    (orders["status"] == "DELIVERED") &
    (orders["created_at"] >= launch_date) &
    (orders["is_night"] == True)
].copy()

# Calculate net revenue
night["net_revenue"] = (
    costs["gross_margin_on_goods"] *
    (night["gmv"] - night["discount"])
    + night["delivery_fee"]
)

# Add rider cost
night["hour"] = night["created_at"].dt.hour

night = night.merge(
    rider_costs,
    on="hour",
    how="left"
)

# Calculate contribution before store cost
packaging = costs["packaging_cost_per_order"]

night["contribution_before_store_cost"] = (
    night["net_revenue"]
    - night["rider_cost_per_order"]
    - packaging
)

# Count calendar nights
last_date = orders["created_at"].max().normalize()

number_of_nights = len(
    pd.date_range(
        start=launch_date.normalize(),
        end=last_date,
        freq="D"
    )
)

# Calculate store cost city-wise
night_stores = stores[stores["night_enabled"] == True]

store_cost_by_city = (
    night_stores.groupby("city")["store_id"].count()
    * number_of_nights
    * costs["night_store_cost_per_store_per_night_inr"]
)

# Calculate city-wise contribution margin
result = night.groupby("city").agg(
    night_orders=("order_id", "count"),
    total_contribution=("contribution_before_store_cost", "sum")
)

result["store_cost"] = store_cost_by_city
result["store_cost"] = result["store_cost"].fillna(0)

result["total_contribution"] -= result["store_cost"]

result["contribution_per_night_order"] = (
    result["total_contribution"] / result["night_orders"]
)

result = result.sort_values("contribution_per_night_order")

print("QUESTION 7: CITY-WISE NIGHT CONTRIBUTION MARGIN")
print("------------------------------------------------")
print(result.round(2).to_string())

print("\nCity with most negative contribution margin:")
print(result["contribution_per_night_order"].idxmin())
