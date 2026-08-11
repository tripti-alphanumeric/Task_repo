import pandas as pd

df = pd.read_csv('orders.csv')

row_count = len(df)                
column_names = list(df.columns)     
data_types = df.dtypes       

print(f"Total Rows: {row_count}")
print(f"Column Names: {column_names}")
print(f"DataTypes {data_types}")

df = df.drop_duplicates(subset=['customer_email'], keep='first')
df = df.dropna(subset=['quantity', 'customer_email'])

df["date_column"] = pd.to_datetime(df["order_date"], format="mixed")
df.to_csv("orders_cleaned.csv", date_format="%Y-%m-%d", index=False)
df1 = pd.read_csv('orders_cleaned.csv')

summary = df1.groupby('product_category').agg(
    total_revenue=('unit_price', 'sum'),
    total_orders=('unit_price', 'count') 
).reset_index()

print(summary)
rows = len(df1);
print(f"Rows in orders_cleaned.csv: {rows}")
