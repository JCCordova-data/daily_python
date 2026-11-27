import pandas as pd

mock_data = {
    "product_id": [101, 102],
    "category": ["electronics", "books"]
}

# Transform the dictionary into a DataFrame
df = pd.DataFrame(mock_data)

# Methods to inspect the initial data
print(df.head())    #Print the first 5 raws (default)
print(df.info())    #Print the schema: data type, null counts, and momory usage