import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
import timeit
import tracemalloc

engine = create_engine('sqlite:///lab.db')

with engine.connect() as conn:
    query = text('Select * From employees Where Department = :dept').bindparams(dept="IT")
    df_it = pd.read_sql_query(query, conn)
    print(df_it)


def filterInPandas():
    with engine.connect() as conn:
        df = pd.read_sql_table('employees_big', conn)
        res = df[(df['department'] == 'IT') & (df['salary'] > 150_000)]
    return res

def filterInSql():
    query = text('''
        Select * From employees_big 
        Where department = :dept And salary > :min_sal
    ''').bindparams(dept='IT', min_sal=150_000)

    with engine.connect() as conn:
        res = pd.read_sql_query(query, conn)
    return res

def measure(func, runs=10):
    tracemalloc.start()
    df_res = func()
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    total_time = timeit.timeit(func, number=runs)
    avg_time = total_time / runs

    return avg_time, peak_mem / 1024 / 1024, df_res.memory_usage(deep=True).sum() / 1024 / 1024

N = 100_000

df_big = pd.DataFrame({
    'id': range(1, N + 1),
    'name': [f'Сотрудник_{i}' for i in range(1, N + 1)],
    'department': np.random.choice(['IT', 'HR', 'Маркетинг', 'Продажи', 'Финансы'], size=N),
    'salary': np.random.randint(40_000, 250_000, size=N),
    'hire_date': '2022-05-10'
})

with engine.begin() as conn:
    df_big.to_sql('employees_big', conn, if_exists='replace', index=False)

time_pd, peak_pd, df_mem_pd = measure(filterInPandas)
time_sql, peak_sql, df_mem_sql = measure(filterInSql)

print(f'Всё в pandas: время = {time_pd}, пиковая занятость RAM = {peak_pd}, обьем dataframe = {df_mem_pd}')
print(f'Фильтр в SQL: время = {time_sql}, пиковая занятость RAM = {peak_sql}, обьем dataframe = {df_mem_sql}')



