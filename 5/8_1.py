import os
os.environ["MODIN_ENGINE"] = "dask"

import timeit
import pandas as pd
import modin.pandas as mpd
from dask.distributed import Client

path = '5/big_data.parquet'

def operation(lib):
    df = lib.read_parquet(path)
    filtered = df[df['value'] > 300]
    res = filtered.groupby(['region', 'category']).agg({
        'value': ['mean', 'max', 'std'],
        'quantity': 'sum'
    })
    _ = res.shape
    return res

if __name__ == "__main__":
    client = Client()

    t_pandas = timeit.timeit(lambda: operation(pd), number=1)
    t_modin = timeit.timeit(lambda: operation(mpd), number=1)

    print("Время выполнения pandas:", t_pandas)
    print("Время выполнения modin:", t_modin)

    client.close()
