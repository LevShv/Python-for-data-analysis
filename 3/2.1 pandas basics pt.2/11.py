import pandas as pd

df4 = pd.read_csv('orders_clean_df4.csv')
df = pd.read_csv('orders.csv')
df5 = df4.copy()

cuts = [0, 1000, 5000, 20000, float('inf')]
names = ['low', 'medium', 'high', 'vip']

df5['revenue_segment'] = pd.cut(
    df5['revenue'], 
    bins=cuts, 
    labels=names, 
    right=False
)

statuses = {
    'new': 'новый',
    'paid': 'оплачен',
    'shipped': 'отправлен',
    'cancelled': 'отменён',
    'returned': 'возврат'
}

df5 = df5.merge(df[['order_id', 'status', 'promo_code']], on='order_id', how='left')

df5['status_ru'] = df5['status'].str.strip().str.lower().map(statuses)
df5['promo_used'] = df5['promo_code'].str.strip() != 'NO_PROMO'

df5 = df5.drop(columns=['status', 'promo_code'])

print(df5)
df5.to_csv('orders_clean_df5.csv', index=False)