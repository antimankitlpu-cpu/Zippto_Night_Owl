
import pandas as pd
import json

# Load data
orders = pd.read_csv("data/orders_analysis_ready.csv")
stores = pd.read_csv("data/stores.csv")
rider_costs = pd.read_csv("data/cost_rider_by_hour.csv")

with open("data/cost_sheet.json", "r") as file:
    costs = json.load(file)

# Convert timestamp
orders["created_at"] = pd.to_datetime(orders["created_at"])

# Filter delivered orders since launch
launch_date = pd.Timestamp("2026-09-28 00:00:00")

df = orders[
    (orders["status"] == "DELIVERED") &
    (orders["created_at"] >= launch_date)
].copy()

# Calculate net revenue
df["net_revenue"] = (
    costs["gross_margin_on_goods"] *
    (df["gmv"] - df["discount"])
    + df["delivery_fee"]
)

# Add rider cost according to order hour
df["hour"] = df["created_at"].dt.hour

df = df.merge(
    rider_costs,
    on="hour",
    how="left"
)

# Add night-enabled store information
df = df.merge(
    stores[["store_id", "night_enabled"]],
    on="store_id",
    how="left"
)

# Separate night and day orders
night = df[df["is_night"] == True].copy()
day = df[df["is_night"] == False].copy()

# Packaging cost
packaging = costs["packaging_cost_per_order"]

# Calculate total night store cost.
# Include every night-enabled store, even if it received zero orders.
number_of_night_stores = stores["night_enabled"].sum()

last_date = orders["created_at"].max().normalize()

number_of_nights = len(
    pd.date_range(
        start=launch_date.normalize(),
        end=last_date,
        freq="D"
    )
)

total_night_store_cost = (
    number_of_night_stores *
    number_of_nights *
    costs["night_store_cost_per_store_per_night_inr"]
)

# Night contribution margin
night_total_margin = (
    night["net_revenue"].sum()
    - night["rider_cost_per_order"].sum()
    - len(night) * packaging
    - total_night_store_cost
)

night_margin_per_order = night_total_margin / len(night)

# Day contribution margin (no night store cost)
day_total_margin = (
    day["net_revenue"].sum()
    - day["rider_cost_per_order"].sum()
    - len(day) * packaging
)

day_margin_per_order = day_total_margin / len(day)

# Display results
print("QUESTION 6: CONTRIBUTION MARGIN")
print("--------------------------------")
print("Night delivered orders:", len(night))
print("Day delivered orders:", len(day))
print("Night-enabled stores:", number_of_night_stores)
print("Number of calendar nights:", number_of_nights)
print("Total night store cost: Rs.", total_night_store_cost)

print("\nNight contribution margin per order: Rs.",
      round(night_margin_per_order, 2))

print("Day contribution margin per order: Rs.",
      round(day_margin_per_order, 2))
