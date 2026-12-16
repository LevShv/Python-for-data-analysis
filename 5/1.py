import pandas as pd
import numpy as np
import timeit

def measure_mem(df):
    return df.memory_usage(deep=True).sum() / (1024 ** 2)

def agr(df):
    return df[df['status'] == 'active']['department'].value_counts()

n = 1_000_000
runs = 10
rng = np.random.default_rng(10)

df_dtype = pd.DataFrame({
    'department' : rng.choice(["HR", "IT", "Menegment", "Marketing"], size=n ),
    'city' : rng.choice(["Тула", "Москва", "Казань", "Новосибирск"], size=n ),
    'status' : rng.choice(["active", "disabled", "waiting"], size=n )    
})

df_arrow = df_dtype.convert_dtypes(dtype_backend='pyarrow')

print(df_dtype.head())
print("Обьем object dtype:", measure_mem(df_dtype), "МБ")
print("Обьем arrow типы:", measure_mem(df_arrow), "МБ")

t_dtype = timeit.timeit(lambda: agr(df_dtype), number=runs) / runs
t_arrow = timeit.timeit(lambda: agr(df_arrow), number=runs) / runs

print("Время агрегации object dtype:", measure_mem(df_dtype))
print("Время агрегации arrow типы:", measure_mem(df_arrow))