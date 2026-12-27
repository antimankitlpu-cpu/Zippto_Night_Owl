
exact_duplicates_removed = 2155
repeated_order_id_rows_removed = 1547

total_duplicates_removed = (
    exact_duplicates_removed + repeated_order_id_rows_removed
)

print("QUESTION 10: DUPLICATE ORDER ROWS")
print("----------------------------------")
print("Exact duplicate rows removed:", exact_duplicates_removed)
print("Repeated order-ID rows removed:", repeated_order_id_rows_removed)
print("Total duplicate rows removed:", total_duplicates_removed)
