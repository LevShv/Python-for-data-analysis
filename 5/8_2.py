import dask.dataframe as dd
from dask.distributed import Client

if __name__ == "__main__":
    client = Client(n_workers=2, memory_limit="256MB")

    ddf = dd.read_parquet("5/big_data.parquet", blocksize="16MB")
    result = ddf[ddf["value"] > 300].groupby("region")["quantity"].sum().compute()

    print(result)
    client.close()