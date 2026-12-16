from datetime import datetime
import pyarrow as pa
import pandas as pd

schema = pa.schema([
    ('id', pa.int64()),
    ('name', pa.string()),
    ('created_at', pa.timestamp('s')),
    ('is_active', pa.bool_())
])

table = pa.table({
    'id': [1, 2, 3, None],
    'name': ['Иван', 'Лев', None, 'Петр'],
    'created_at': [
        datetime(2026, 12, 16, 10, 0, 0),
        datetime(2026, 12, 16, 11, 30, 0),
        datetime(2026, 12, 16, 14, 15, 0),
        None
    ],
    'is_active': [True, False, True, None]
}, schema=schema)


print(table)
df1 = table.to_pandas(types_mapper=pd.ArrowDtype)
df2 = table.to_pandas()

print(df1)
print(df1.info())
print(df2)
print(df2.info())

input_df = table.to_pandas(types_mapper=pd.ArrowDtype)

