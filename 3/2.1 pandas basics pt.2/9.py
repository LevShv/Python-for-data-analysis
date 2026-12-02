import pandas as pd

df2 = pd.read_csv('orders_clean_df2.csv')
df = pd.read_csv('orders.csv')
df3 = df2.copy()

df3['order_date'] = pd.to_datetime(df3['order_date'])

df3['order_year'] = df3['order_date'].dt.year
df3['order_month'] = df3['order_date'].dt.month
df3['order_quarter'] = df3['order_date'].dt.quarter

df3['order_weekday'] = df3['order_date'].dt.day_name()

df3['is_weekend'] = df3['order_date'].dt.weekday >= 5

df3 = df3.merge(df[['order_id', 'delivery_days']], on='order_id', how='left')
df3['delivery_date'] = df3['order_date'] + pd.to_timedelta(df3['delivery_days'], unit='D')
df3 = df3.drop(columns=['delivery_days'])


df3['days_to_month_end'] = df3['order_date'].dt.days_in_month - df3['order_date'].dt.day

print(df3)
df3.to_csv('orders_clean_df3.csv', index=False)