import pandas as pd

df1 = pd.read_csv('orders_clean.csv')
df2 = df1.copy()
df2['revenue_rank'] = df2['revenue'].rank(method='dense', ascending=False).astype(int)

df = pd.read_csv('orders.csv')
df2['order_date'] = df['order_date']
df2 = df2.sort_values(by=['revenue_rank', 'order_date'], ascending=[False, True]).reset_index(drop=True)

print(df2)
df2.to_csv('orders_clean_df2.csv', index=False)