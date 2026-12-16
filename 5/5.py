import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc

path = "5/lab_data.csv"
df = pd.read_csv(path)
table = pa.Table.from_pandas(df)

print(table.schema)
print("Количество строк:", table.num_rows)

f_table = table.filter((pc.field("value") > 0) & (pc.field("category") != "D"))
print("Количество строк после фильрации:", f_table.num_rows)

agg_table = f_table.group_by("category").aggregate([
    ("value", "mean")
])
print(agg_table)

pd_b = f_table.to_pandas(types_mapper=pd.ArrowDtype)
print(pd_b.info())

print("Типы столбцов:")
print(pd_b.dtypes)