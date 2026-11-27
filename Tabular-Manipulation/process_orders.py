import pandas as pd

raw_orders = {
    "order_id": ["ORD-001", "ORD-002", "ORD-003", "ORD-004", "ORD-005", "ORD-006"],
    "customer_email": ["john@example.com", None, "sarah@domain.com", "mike@example.com", "anna@domain.com", None],
    "order_total": [150.50, 99.99, None, 200.00, 45.00, 120.00],
    "status": ["completed", "pending", "completed", "cancelled", "completed", "pending"]
}

# Transform the raw data into a DataFrame
df_orders = pd.DataFrame(raw_orders)

# Fill the null values of order_total into a 0.0
df_orders["order_total"] = df_orders["order_total"].fillna(0.0)

# Filter where Customer email is NaN
df_valid_emails = df_orders[df_orders["customer_email"].notna()]

# Just orders that have a "completed" status
mask = df_orders["status"] == "completed"
df_completed = df_orders[mask]

# Total revenue by status
df_revenue_by_status = df_orders.groupby("status")["order_total"].sum().reset_index()

# How many orders there are for each state
df_count_by_status = df_orders.groupby("status")["order_id"].count().reset_index()

print(df_revenue_by_status.head(10))
print("")
print(df_count_by_status.head(10))