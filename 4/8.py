import sqlite3
import timeit
import duckdb
import pandas as pd

prev_db_path = '4/db_7task.db'
parquet_path = '4/employees.parquet'
temp_sqlite_path = '4/temp_duck_test.db'

with sqlite3.connect(prev_db_path) as conn:
    df = pd.read_sql_query('Select * From employees', conn)

df.to_parquet(parquet_path, index=False)

def run_duckdb():
    with duckdb.connect() as duck_conn:
        query = f'''
            Select 
                department,
                Count(*) as cnt,
                Sum(salary) as total_salary
            From '{parquet_path}'
            Group By department
        '''

        return duck_conn.execute(query).df()

def run_sqlite_chain():
    with sqlite3.connect(temp_sqlite_path) as conn:

        df.to_sql('employees', conn, if_exists='replace', index=False)
        query = '''
            Select 
                department,
                Count(*) as cnt,
                Sum(salary) as total_salary
            From employees
            Group By department
        '''
        return pd.read_sql_query(query, conn)

df_result = run_duckdb()
print('Результат аналитического запроса:')
print(df_result, '\n')

t_duck = timeit.timeit(run_duckdb, number=10) / 10
t_sqlite = timeit.timeit(run_sqlite_chain, number=10) / 10

print(f'DuckDB напрямую по Parquet: {t_duck}')
print(f'Цепочка pandas -> SQLite -> pandas: {t_sqlite}')

