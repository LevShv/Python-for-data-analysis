import random
import string
import numpy as np
import pandas as pd

path = "5/lab_data.csv"
n = 200_000
rng = np.random.default_rng(42)

def make_desc():
    if random.random() < 0.15:
        return None
    length = random.randint(20, 50)
    return ''.join(random.choices(string.ascii_letters, k=length))

df = pd.DataFrame({
    'id': range(1, n + 1),
    'category': rng.choice(['A', 'B', 'C', 'D'], size=n),
    'description': [make_desc() for _ in range(n)],
    'value': rng.uniform(0, 1000, size=n)
})

print(df.head())
df.to_csv('5/lab_data.csv', index=False)

df_st = pd.read_csv(path)

df_arrow = pd.read_csv(path, dtype_backend="pyarrow")

print("Типы столбцов при стандартном чтении:")
print(df_st.dtypes)
mem_std = df_st.memory_usage(deep=True).sum() / (1024 ** 2)
print(f"Суммарная память: {mem_std:.2f} МБ\n")

print("Типы столбцов pyarrow:")
print(df_arrow.dtypes)
mem_arrow = df_arrow.memory_usage(deep=True).sum() / (1024 ** 2)
print(f"Суммарная память: {mem_arrow:.2f} МБ")