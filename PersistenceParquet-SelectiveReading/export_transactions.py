import pandas as pd

raw_transactions = {
    "transaction_id": ["000104", "000105", "000106", "000107", "000108"],
    "account_code": ["00451", "00452", "00451", "00988", "00452"],
    "amount_usd": [1250.00, 45.50, 9800.75, 310.20, 15.00],
    "currency": ["USD", "USD", "USD", "USD", "USD"],
    "is_flagged": [False, False, True, False, False],
}

# Converting raw data into a DataFrame
df_transactions = pd.DataFrame(raw_transactions)

# Persisting raw data in the right path, using 'pyarrow'
df_transactions.to_parquet("data/transactions.parquet", engine="pyarrow", index=False)

# Read the disk only necessary columns
df_fraud_view = pd.read_parquet(
    "data/transactions.parquet",
    columns=["transaction_id", "amount_usd", "is_flagged"],
    engine="pyarrow"
)

# Printing the results
print(df_fraud_view)
print(df_fraud_view.info())