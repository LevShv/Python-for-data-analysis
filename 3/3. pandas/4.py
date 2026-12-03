import pandas as pd
import os
import timeit

df = pd.read_csv('employees.csv')
variants = ['snappy', 'gzip', 'brotli']

for v in variants:
    df.to_parquet(f'employees_{v}.parquet', compression=v)

print("Размер файла CSV:", os.path.getsize('employees.csv'))

for v in variants:
    pq_size = os.path.getsize(f'employees_{v}.parquet')
    print("Размер файла", v, pq_size)

csv_time = timeit.timeit(lambda: pd.read_csv('employees.csv'), number=100)
pq_time = timeit.timeit(lambda: pd.read_parquet('employees_snappy.parquet'), number=100)

print(f"Время чтения CSV: {csv_time:.4f}")
print(f"Время чтения Parquet: {pq_time:.4f}")

df_sub = pd.read_parquet('employees_snappy.parquet', columns=['name', 'salary'])
print(df_sub)

df_pq = pd.read_parquet('employees_snappy.parquet')
print(df_pq.dtypes)
