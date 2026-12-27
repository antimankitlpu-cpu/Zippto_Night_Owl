
import pandas as pd

# Load data
orders = pd.read_csv("data/orders_analysis_ready.csv")
assignment = pd.read_csv("data/experiment_assignment.csv")

# Filter delivered night orders since launch
night_orders = orders[
    (orders["status"] == "DELIVERED") &
    (orders["since_launch"] == True) &
    (orders["is_night"] == True)
].copy()

# Count night orders per customer
customer_orders = (
    night_orders.groupby("customer_id")
    .size()
    .reset_index(name="night_orders")
)

# Merge with experiment assignment
result = assignment.merge(
    customer_orders,
    on="customer_id",
    how="left"
)

# Customers with no night orders get zero
result["night_orders"] = result["night_orders"].fillna(0)

# Group-wise calculation
group_result = result.groupby("experiment_group").agg(
    assigned_users=("customer_id", "count"),
    total_night_orders=("night_orders", "sum")
)

group_result["orders_per_user"] = (
    group_result["total_night_orders"] /
    group_result["assigned_users"]
)

# Calculate lift
free_rate = group_result.loc["free_delivery", "orders_per_user"]
control_rate = group_result.loc["control", "orders_per_user"]

lift = ((free_rate - control_rate) / control_rate) * 100

# Display results
print("QUESTION 12: EXPERIMENT ANALYSIS")
print("---------------------------------")
print(group_result.round(4).to_string())

print("\nFree-delivery group orders per user:", round(free_rate, 4))
print("Control group orders per user:", round(control_rate, 4))
print("Lift:", round(lift, 2), "%")
