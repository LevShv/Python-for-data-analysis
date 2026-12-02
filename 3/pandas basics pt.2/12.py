import pandas as pd
import numpy as np

df5 = pd.read_csv('orders_clean_df5.csv')
df = pd.read_csv('orders.csv')
df6 = df5.copy()

df6 = df6.merge(df[['order_id', 'status', 'delivery_days', 'manager']], on='order_id', how='left')

conditions = [
    (df6['status'] == 'cancelled') | (df6['status'] == 'returned'),
    (df6['revenue'] >= 20000) & (df6['delivery_days'] <= 3),
    (df6['revenue'] >= 5000) 
]

results = [
    'archive',
    'A',
    'B'
]

df6['priority'] = np.select(conditions, results, default='C')

df6['manager_email'] = df6['manager'].str.strip().str.lower().str.replace(' ', '.') + '@shop.ru'

df6['final_comment'] = df6['client_clean'] + ': ' + df6['priority'] + ', ' + df6['revenue_segment']

df6 = df6.drop(columns=['order_id', 'status', 'delivery_days', 'manager'])

print(df6)
df6.to_csv('final.csv', index=False)