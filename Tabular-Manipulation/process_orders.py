import pandas as pd

raw_orders = {
    "order_id": ["ORD-001", "ORD-002", "ORD-003", "ORD-004", "ORD-005", "ORD-006"],
    "customer_email": ["john@example.com", None, "sarah@domain.com", "mike@example.com", "anna@domain.com", None],
    "order_total": [150.50, 99.99, None, 200.00, 45.00, 120.00],
    "status": ["completed", "pending", "completed", "cancelled", "completed", "pending"]
}

df_orders = pd.DataFrame(raw_orders)

print(df_orders.head())
print(df_orders.info())