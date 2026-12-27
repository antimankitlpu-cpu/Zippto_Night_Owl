
import pandas as pd

# Load cleaned analysis data
df = pd.read_csv("data/orders_analysis_ready.csv")

# Filter delivered night orders since launch
night_orders = df[
    (df["status"] == "DELIVERED") &
    (df["since_launch"] == True) &
    (df["is_night"] == True)
].copy()

# Count night orders per customer
customer_orders = night_orders.groupby("customer_id").size()

# Customers with at least one night order
total_customers = len(customer_orders)

# Customers with 2 or more night orders
repeat_customers = (customer_orders >= 2).sum()

# Calculate repeat rate
repeat_rate = (repeat_customers / total_customers) * 100

print("QUESTION 8: NIGHT REPEAT RATE")
print("--------------------------------")
print("Customers with at least one night order:", total_customers)
print("Customers with 2 or more night orders:", repeat_customers)
print("Night Repeat Rate:", round(repeat_rate, 2), "%")
