import timeit
import numpy as np
import pandas as pd
import dask.dataframe as dd

path = '5/big_data.parquet'
n = 5_000_000
rng = np.random.default_rng(42)

df = pd.DataFrame({
    'id': np.arange(1, n + 1),
    'category': rng.choice(['A', 'B', 'C', 'D', 'E'], size=n),
    'region': rng.choice(['North', 'South', 'West', 'East'], size=n),
    'value': rng.uniform(10.0, 1000.0, size=n),
    'quantity': rng.integers(1, 50, size=n)
})

df.to_parquet(path, index=False)
ddf = dd.read_parquet(path, blocksize='32MB')

if ddf.npartitions < 4:
    ddf = ddf.repartition(npartitions=8)

print("Количество партиций:",ddf.npartitions)

query = (
    ddf[ddf['value'] > 500]
    .groupby(['region', 'category'])['quantity']
    .mean()
)

dask_result = query.compute()
print(dask_result.head())

def run_pandas():
    pdf = pd.read_parquet(path)
    return pdf[pdf['value'] > 500].groupby(['region', 'category'])['quantity'].mean()

def run_dask():
    ddf_run = dd.read_parquet(path).repartition(npartitions=8)
    return ddf_run[ddf_run['value'] > 500].groupby(['region', 'category'])['quantity'].mean().compute()

t_pandas = timeit.timeit(lambda: run_pandas(), number=1)
t_dask = timeit.timeit(lambda: run_dask(), number=1)

print("Время выполнения pandas:", t_pandas)
print("Время выполнения dask:", t_dask)
