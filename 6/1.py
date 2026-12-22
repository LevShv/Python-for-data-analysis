import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 100

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=n, freq="D"),
    "category": rng.choice(["A", "B", "C"], size=n, p=[0.5, 0.3, 0.2]),
    "revenue_rub": rng.normal(loc=50_000, scale=8_000, size=n).round(0),
    "orders": rng.poisson(lam=25, size=n),
})

print(df.head())
df.to_parquet("6/data.parquet", index=False)