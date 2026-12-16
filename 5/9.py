import timeit
import numpy as np
import pandas as pd
import dask.dataframe as dd

path = "5/arrow_big.parquet"

def run_pandas_numpy():
    df = pd.read_parquet(path)
    return df[df["value"] > 500].groupby(["region", "category"]).agg({"value": "mean", "quantity": "sum"})

def run_pandas_arrow():
    df = pd.read_parquet(path, dtype_backend="pyarrow")
    return df[df["value"] > 500].groupby(["region", "category"]).agg({"value": "mean", "quantity": "sum"})

def run_dask_arrow():
    ddf = dd.read_parquet(path, dtype_backend="pyarrow").repartition(npartitions=8)
    return ddf[ddf["value"] > 500].groupby(["region", "category"]).agg({"value": "mean", "quantity": "sum"}).compute()

if __name__ == "__main__":
    n = 5_000_000
    rng = np.random.default_rng(42)

    df_init = pd.DataFrame({
        "id": pd.Series(np.arange(1, n + 1), dtype="int64[pyarrow]"),
        "region": pd.Series(rng.choice(["North", "South", "West", "East"], size=n), dtype="string[pyarrow]"),
        "category": pd.Series(rng.choice(["A", "B", "C", "D", "E"], size=n), dtype="string[pyarrow]"),
        "value": pd.Series(rng.uniform(10.0, 1000.0, size=n), dtype="float64[pyarrow]"),
        "quantity": pd.Series(rng.integers(1, 50, size=n), dtype="int64[pyarrow]")
    })
    df_init.to_parquet(path, engine="pyarrow", index=False)
    del df_init

    t_np = timeit.timeit(lambda: run_pandas_numpy(), number=1)
    t_pa = timeit.timeit(lambda: run_pandas_arrow(), number=1)
    t_da = timeit.timeit(lambda: run_dask_arrow(), number=1)

    print("Классический pandas:", t_np)
    print("pandas с arrow:", t_pa)
    print("dask с arrow:", t_da)
