import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import pyarrow.dataset as ds

path = '5/sales_parquet'
n = 300_000
rng = np.random.default_rng(10)

start_date = np.datetime64('2023-01-01')
end_date = np.datetime64('2025-01-01')
days_range = (end_date - start_date).astype(int)
cust_nums = rng.integers(1, 50_001, size=n)

df = pd.DataFrame({
    'order_id': np.arange(1, n + 1),
    'region': rng.choice(['North', 'South', 'West', 'East'], size=n),
    'order_date': start_date + rng.integers(0, days_range, size=n).astype('timedelta64[D]'),
    'amount': np.round(rng.uniform(10.0, 5000.0, size=n), 2),
    'customer': [f'cust_{i}' for i in cust_nums]
})

print(df.head())

df['year'] = df['order_date'].dt.year
print(df.head())


table = pa.Table.from_pandas(df, preserve_index=False)
pq.write_to_dataset(
    table,
    root_path=path,
    partition_cols=['region', 'year']
)

df_pd = pd.read_parquet(
    path,
    filters=[
        ('region', '==', 'North'),
        ('amount', '>', 500)
    ],
    dtype_backend='pyarrow'
)

dataset = ds.dataset(path, format='parquet', partitioning='hive')

print("До фильтра:", len(list(dataset.get_fragments())))
print("После фильтра:", len(list(dataset.get_fragments(ds.field('region') == 'North'))))

cond = (ds.field('region') == 'North') & (ds.field('amount') > 500)
df_ds = dataset.to_table(filter=cond).to_pandas(types_mapper=pd.ArrowDtype)

print(df.head())
print(df.dtypes)

print("Строки pd.read_parquet:", len(df_pd))
print("Строки pyarrow.dataset:", len(df_ds))