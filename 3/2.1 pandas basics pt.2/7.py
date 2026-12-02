import pandas as pd

df = pd.read_csv('orders.csv')
df1 = pd.DataFrame()

df1['order_id'] = df['order_id']
df1['client_clean'] = df['client'].str.strip().str.title()
df1['city_clean'] = df['city'].str.strip().str.title()
df1['category_clean'] = df['category'].str.strip().str.lower()
df1['product'] = df['product'].str.strip().str.upper()
df1['revenue'] = (df['qty'] * df['price'] * (1 - df['discount'])).round(2)

print(df1)
df1.to_csv('orders_clean.csv', index=False)