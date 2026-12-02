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

df5['status_ru'] = df['status'].str.strip().map(statuses)

df5['romo_used'] = df['promo_code'] != 'NO_PROMO'

print(df5)
df5.to_csv('orders_clean_df5.csv', index=False)