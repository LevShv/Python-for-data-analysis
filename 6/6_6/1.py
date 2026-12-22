import numpy as np
import pandas as pd

rng = np.random.default_rng(12)
n = 100

channel = rng.choice(["organic", "ads", "email", "social"], size=n, p=[0.35, 0.30, 0.15, 0.20])
base_conv = {"organic": 3.8, "ads": 2.4, "email": 5.2, "social": 1.9}

users = rng.integers(200, 2000, size=n)
conversion = rng.normal(pd.Series(channel).map(base_conv), 0.5).clip(0.5, 12.0).round(2)
revenue = (users * conversion / 100 * rng.uniform(1800, 3200, size=n)).round(2)

df = pd.DataFrame({
    "date": pd.date_range("2026-01-01", periods=n, freq="D"),
    "revenue": revenue,
    "users": users,
    "conversion": conversion,
    "channel": channel,
    "region": rng.choice(["North", "South", "East", "West"], size=n),
})

df.to_parquet("6/data.parquet", index=False)
