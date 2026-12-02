import pandas as pd

df3 = pd.read_csv('orders_clean_df3.csv')
df = pd.read_csv('orders.csv')
df4 = df3.copy()

df4['duplicate_group_flag'] = df4.duplicated(subset=['client_clean', 'order_date', 'product'], keep=False)

df4 = df4.sort_values(by=['revenue'], ascending=[False]).reset_index(drop=True)
df4 = df4.drop_duplicates(
    subset=['client_clean', 'order_date', 'product'], 
    keep='first'
).reset_index(drop=True)

df4['order_id'] = df['order_id']
df4 = df4.sort_values(by=['order_id'], ascending=[True]).reset_index(drop=True)

print(df4)
df4.to_csv('orders_clean_df4.csv', index=False)