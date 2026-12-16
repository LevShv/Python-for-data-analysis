import numpy as np
import pandas as pd
import pyarrow as pa

n = 1_000_000
rng = np.random.default_rng(10)

data = rng.integers(0, 1000, size=n)

s = pd.Series(data, dtype='int64[pyarrow]')

mask = rng.random(n) < 0.2
s[mask] = pd.NA

s1 = pd.Series(["HR", "IT", "Menegment", None, "Marketing"], dtype=pd.ArrowDtype(pa.string()))
s2 = pd.Series(["HR", "IT", "Menegment", None, "Marketing"], dtype='string[pyarrow]')

print(s1)
print(s2)

df = pd.read_parquet('4/employees.parquet', dtype_backend="pyarrow")

print(df.head())


df_arrow = pd.DataFrame({
    'department' : pd.Series(rng.choice(["HR", "IT", "Menegment", "Marketing"], size=n ), dtype='string[pyarrow]'),
    'city' : pd.Series(rng.choice(["Тула", "Москва", "Казань", "Новосибирск"], size=n ), dtype=pd.ArrowDtype(pa.string())),
    'score' : pd.Series(rng.integers(0, 100, size=n), dtype='int64[pyarrow]')    
})

path = "5/arrow.parquet"
df_arrow.to_parquet(path, engine='pyarrow', index=False)
df_loaded = pd.read_parquet(path, engine='pyarrow', dtype_backend='pyarrow')

print("Типы до записи:\n", df_arrow.dtypes, "\n")
df_arrow.info(memory_usage='deep')

print("Типы после чтения:\n", df_loaded.dtypes, "\n")
df_loaded.info(memory_usage='deep')

