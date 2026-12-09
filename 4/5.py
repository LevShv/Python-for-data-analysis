import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
import timeit
import tracemalloc

engine = create_engine('sqlite:///lab.db')
N = 2_000_000

random_days = np.random.randint(0, 1825, size=N)
start_date = pd.to_datetime('2020-01-01')
random_dates = (start_date + pd.to_timedelta(random_days, unit='D')).strftime('%Y-%m-%d')

df_big = pd.DataFrame({
    'id': range(1, N + 1),
    'name': [f'Событие_{i}' for i in range(1, N + 1)],
    'date': random_dates
})

with engine.begin() as conn:
    df_big.to_sql('events', conn, if_exists='replace', index=False)

def readSql():
    with engine.connect() as conn:
        df = pd.read_sql_table('events', conn)
    return df

def readChunksAgr():
    with engine.connect() as conn:
        chunks = pd.read_sql_query(
            text('Select * From events'), 
            conn, 
            chunksize=100_000
        )

    for chunk in chunks:
        count += chunk['date'].str.startswith('2022-').sum()
    return count

def readSqlAgr():
    with engine.connect() as conn:
        query_sql = text(
            "Select count(*) From events Where date Like '2022-%'"
        )
        return conn.execute(query_sql).scalar()


def measure(func, runs=10):
    tracemalloc.start()
    res = func()
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return peak_mem / 1024 / 1024, res
mem_sql_read, _ = measure(readSql)
mem_chunks, res_chunks = measure(readSqlAgr)
mem_sql, res_sql = measure(readSqlAgr)

print(f'Чтение через Read_Sql пиковая занятость RAM = {mem_sql_read}')
print(f'Агрегация через Read_Chunks пиковая занятость RAM = {mem_chunks}, результат агрегации: {res_chunks}')
print(f'Агрегация через Sql пиковая занятость RAM = {mem_sql}, результат агрегации: {res_sql}')


